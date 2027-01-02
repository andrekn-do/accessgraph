"""Focused-acquisition runner for the Course Portal SPA (mirrors the Booking runner).

The profile is injected before the SPA loads through a window global; it is
never written into the DOM. Each functional state is reached through a real
route load and validated by its route and level-one heading.
"""
from __future__ import annotations

import asyncio
import json
from contextlib import asynccontextmanager
from dataclasses import dataclass
from typing import Any, AsyncIterator
from urllib.parse import urlsplit

from playwright.async_api import Browser, BrowserContext, Page


COURSE_PROFILE_GLOBAL = "__ACCESSGRAPH_COURSE_PORTAL_PROFILE__"
COURSE_CLEAN_INITIAL_STATE_GLOBAL = "__ACCESSGRAPH_COURSE_PORTAL_CLEAN_INITIAL_STATE__"
COURSE_RESOLVED_CLEAN_INITIAL_STATE_GLOBAL = (
  "__ACCESSGRAPH_COURSE_PORTAL_RESOLVED_CLEAN_INITIAL_STATE__")
COURSE_CLEAN_PROFILE = "course-portal-clean"
ACTION_TIMEOUT_MS = 10_000
VIEWPORT = {"width": 1280, "height": 900}

STATE_ROUTES = {
  "catalog": ("/catalog", "Course catalogue"),
  "my-courses": ("/my-courses", "My courses"),
  "course": ("/course/data-analysis", "Data Analysis Basics"),
  "lesson-1": ("/course/data-analysis/lesson-1", "Lesson 1: Reading bar charts"),
  "lesson-2": ("/course/data-analysis/lesson-2", "Lesson 2: Mean and median"),
  "statistics": ("/course/statistics", "Statistics for Research"),
  "spanish": ("/course/spanish", "Español conversacional A1"),
  "spanish-intro": ("/course/spanish/intro", "Introducción al curso"),
  "grades": ("/grades", "Grades"),
  "enroll": ("/enroll", "Enroll in a course"),
  "help": ("/help", "Help"),
  "quiz-1": ("/course/data-analysis/quiz-1", "Module 1 quiz"),
}
SUPPORTED_FUNCTIONAL_STATES = tuple(STATE_ROUTES)


class CoursePortalRunnerError(RuntimeError):
  """Raised when a Course Portal run cannot establish its requested state."""


@dataclass(frozen=True)
class CoursePortalState:
  benchmark_state_id: str
  route: str
  heading: str


BENCHMARK_STATE_IDS = {
  "catalog": "CP-S001",
  "my-courses": "CP-S002",
  "course": "CP-S003",
  "lesson-1": "CP-S004",
  "lesson-2": "CP-S005",
  "statistics": "CP-S006",
  "spanish": "CP-S007",
  "spanish-intro": "CP-S008",
  "grades": "CP-S009",
  "enroll": "CP-S010",
  "help": "CP-S011",
  "quiz-1": "CP-S012",
}


def _unique_states_by_route(states: dict[str, CoursePortalState]) -> dict[str, CoursePortalState]:
  by_route: dict[str, CoursePortalState] = {}
  for name, state in states.items():
    if not state.route or not state.benchmark_state_id:
      raise CoursePortalRunnerError(f"Course state {name!r} has incomplete canonical identity")
    if state.route in by_route:
      raise CoursePortalRunnerError(f"Multiple Course states use canonical route {state.route!r}")
    by_route[state.route] = state
  return by_route


if BENCHMARK_STATE_IDS.keys() != STATE_ROUTES.keys():
  raise CoursePortalRunnerError("Course state routes and canonical ids must define the same states")

COURSE_PORTAL_STATES = {
  name: CoursePortalState(BENCHMARK_STATE_IDS[name], route, heading)
  for name, (route, heading) in STATE_ROUTES.items()
}
COURSE_PORTAL_STATES_BY_ROUTE = _unique_states_by_route(COURSE_PORTAL_STATES)
BENCHMARK_STATE_IDS_BY_ROUTE = {
  state.route: state.benchmark_state_id
  for state in COURSE_PORTAL_STATES.values()
}


def course_benchmark_state_id_for_url(url: str, *, required: bool = True) -> str:
  """Resolve a canonical Course page state without conflating transient UI conditions."""
  route = urlsplit(url).path
  state = COURSE_PORTAL_STATES_BY_ROUTE.get(route)
  if state is not None:
    return state.benchmark_state_id
  if required:
    raise CoursePortalRunnerError(f"No canonical Course state is defined for route {route!r}")
  return ""


@dataclass(frozen=True)
class CoursePortalRunSession:
  page: Page
  context: BrowserContext
  base_url: str
  profile: str | None
  requested_state: str
  reached_route: str
  requested_initial_state: dict[str, Any] | None
  normalized_initial_state: dict[str, Any] | None


async def expect_route(page: Page, route: str, heading: str) -> None:
  await page.locator('[data-testid="course-portal-app"]').wait_for(state="visible", timeout=ACTION_TIMEOUT_MS)
  actual = urlsplit(page.url).path
  if actual != route:
    raise AssertionError(f"Expected course portal route {route!r}, got {actual!r}")
  h1 = (await page.locator("main h1").inner_text(timeout=ACTION_TIMEOUT_MS)).strip()
  if h1 != heading:
    raise AssertionError(f"Expected h1 {heading!r} on {route!r}, got {h1!r}")


async def reach_state(page: Page, base_url: str, target_state: str) -> None:
  route, heading = STATE_ROUTES[target_state]
  await page.goto(f"{base_url.rstrip('/')}{route}", wait_until="domcontentloaded", timeout=ACTION_TIMEOUT_MS)
  await expect_route(page, route, heading)
  if target_state in {"lesson-1", "lesson-2"}:
    await wait_for_caption_cues(page)


async def wait_for_caption_cues(page: Page) -> None:
  """Wait until the lesson video's caption track has loaded its cues."""
  await page.wait_for_function(
    """() => {
      const track = document.querySelector('video track');
      return !!(track && track.readyState === 2 && track.track && track.track.cues && track.track.cues.length);
    }""",
    timeout=ACTION_TIMEOUT_MS,
  )


@asynccontextmanager
async def open_course_portal_run(
  browser: Browser,
  *,
  base_url: str,
  profile: str | None = None,
  target_state: str = "catalog",
  initial_state: dict[str, Any] | None = None,
) -> AsyncIterator[CoursePortalRunSession]:
  if target_state not in STATE_ROUTES:
    raise CoursePortalRunnerError(
      f"Unsupported course portal state {target_state!r}; expected one of {', '.join(STATE_ROUTES)}"
    )
  if initial_state is not None:
    if not isinstance(initial_state, dict):
      raise CoursePortalRunnerError("Course clean initial state must be an object")
    if profile != COURSE_CLEAN_PROFILE:
      raise CoursePortalRunnerError(
        "Course clean initial state requires the course-portal-clean profile")
  context = await browser.new_context(viewport=VIEWPORT)
  try:
    initial_values = {COURSE_PROFILE_GLOBAL: profile}
    if initial_state is not None:
      initial_values[COURSE_CLEAN_INITIAL_STATE_GLOBAL] = initial_state
    await context.add_init_script(script=(
      "Object.assign(window, " + json.dumps(initial_values, separators=(",", ":")) + ");"
    ))
    page = await context.new_page()
    page.set_default_timeout(ACTION_TIMEOUT_MS)
    page_errors: list[str] = []
    page.on("pageerror", lambda error: page_errors.append(str(error)))
    try:
      await reach_state(page, base_url, target_state)
      await asyncio.sleep(0)
      if page_errors:
        raise AssertionError("; ".join(page_errors))
      actual_profile = await page.evaluate(f"window[{json.dumps(COURSE_PROFILE_GLOBAL)}]")
      if actual_profile != profile:
        raise AssertionError(f"Injected profile changed: expected {profile!r}, got {actual_profile!r}")
      actual_requested = await page.evaluate(
        f"window[{json.dumps(COURSE_CLEAN_INITIAL_STATE_GLOBAL)}] ?? null")
      normalized_initial_state = await page.evaluate(
        f"window[{json.dumps(COURSE_RESOLVED_CLEAN_INITIAL_STATE_GLOBAL)}] ?? null")
      if actual_requested != initial_state:
        raise AssertionError(
          f"Injected initial state changed: expected {initial_state!r}, got {actual_requested!r}")
      if normalized_initial_state != initial_state:
        raise AssertionError(
          "Course Portal did not resolve the requested clean initial state exactly: "
          f"expected {initial_state!r}, got {normalized_initial_state!r}")
    except Exception as exc:
      raise CoursePortalRunnerError(
        f"Course portal runner failed (profile={profile!r}, state={target_state!r}, url={base_url!r}): {exc}"
      ) from exc
    yield CoursePortalRunSession(
      page=page,
      context=context,
      base_url=base_url.rstrip("/"),
      profile=profile,
      requested_state=target_state,
      reached_route=urlsplit(page.url).path,
      requested_initial_state=initial_state,
      normalized_initial_state=normalized_initial_state,
    )
  finally:
    await context.close()
