"""Clean Course Portal baseline: every route loads with its title, language and heading, and acquisition works."""
from __future__ import annotations

from urllib.parse import urlsplit

from extension.scripts.course_portal.runner import BENCHMARK_STATE_IDS_BY_ROUTE, STATE_ROUTES

from .helpers import CLEAN, capture, course_browser, course_spa, open_course_portal_run, resolve_profile, run_async  # noqa: F401

EXPECTED_TITLES = {
  "catalog": ("Course catalogue | Halden Academy", "en"),
  "my-courses": ("My courses | Halden Academy", "en"),
  "course": ("Data Analysis Basics | Halden Academy", "en"),
  "lesson-1": ("Lesson 1: Reading bar charts | Halden Academy", "en"),
  "lesson-2": ("Lesson 2: Mean and median | Halden Academy", "en"),
  "statistics": ("Statistics for Research | Halden Academy", "en"),
  "spanish": ("Conversational Spanish | Halden Academy", "en"),
  "spanish-intro": ("Introducción al curso | Halden Academy", "es"),
  "grades": ("Grades - Autumn term | Halden Academy", "en"),
  "enroll": ("Enroll | Halden Academy", "en"),
  "help": ("Help | Halden Academy", "en"),
  "quiz-1": ("Module 1 quiz | Halden Academy", "en"),
}


def test_clean_profile_has_no_seeds():
  resolved = resolve_profile(CLEAN)
  assert resolved["seeds"] == [] and resolved["effects"] == {}


def test_every_route_loads_clean(course_spa, course_browser, tmp_path):
  async def verify():
    _, browser = course_browser
    for state, (route, heading) in STATE_ROUTES.items():
      async with open_course_portal_run(browser, base_url=course_spa.base_url, profile=CLEAN, target_state=state) as run:
        title, lang = EXPECTED_TITLES[state]
        assert urlsplit(run.page.url).path == route
        assert await run.page.title() == title
        assert await run.page.locator("html").get_attribute("lang") == lang
        assert await run.page.locator("main h1").inner_text() == heading
        assert await run.page.locator('[data-testid="skip-link"]').get_attribute("href") == "#main-content"
        html = await run.page.content()
        assert "cp-sem" not in html and "course-portal-clean" not in html
        record = await capture(run.page, tmp_path / state, state_name=state, action_path=[f"open {route}"], selectors=["main h1"])
        assert record.route == route
        assert record.benchmark_state_id == BENCHMARK_STATE_IDS_BY_ROUTE[route]

  run_async(course_browser, verify())


def test_lesson_1_captions_load_in_clean_state(course_spa, course_browser):
  async def verify():
    _, browser = course_browser
    async with open_course_portal_run(browser, base_url=course_spa.base_url, profile=CLEAN, target_state="lesson-1") as run:
      cues = await run.page.evaluate("() => Array.from(document.querySelector('video track').track.cues).map(c => c.text)")
      assert cues[1] == "This chart compares sales across four regions."
      assert await run.page.locator("video").get_attribute("src") == "/media/lesson-1.mp4"

  run_async(course_browser, verify())
