"""The previous selection, not the new day's slots, establishes the heading fault.

Acquisition: move the pointer to the date field before changing dates. Otherwise a
June 18 button may inherit hover styling at the previous slot's screen position.
"""

import asyncio
from pathlib import Path

from src.analysis.evaluation.seeded_scorer import SeededScorerOptions, score_seeded_experiment
from src.analysis.confirmation import reader, context_policy, prompt_builder
from src.analysis.evaluation.benchmark_registry import load_benchmark_registry
from scripts.benchmarks.booking import runner, spa_process
from src.analysis.candidates import build_semantic_candidates
from src.crawler.state.focused_run import (
  FocusedRunRecorder, FocusedStateSpec, capture_focused_transition_trigger,
)
from playwright.async_api import async_playwright


CASE = "bs-sem-163"
REGISTRY = Path(__file__).resolve().parents[3] / "benchmarks/registry/benchmark-case-registry.json"
VARIANT = next(v for v in load_benchmark_registry(REGISTRY)["variants"] if v["variant_id"] == CASE)
EDGE = VARIANT["expected_incoming_transition"]
DATE = EDGE["action"]["selector"]


async def change(page, folder, time):
  date = page.locator(DATE)
  rec = FocusedRunRecorder(
    run_dir=folder, app_name=VARIANT["app"], benchmark_name=CASE, source_script=Path(__file__).name,
  )
  state, = VARIANT["expected_state"]["benchmark_state_ids"]
  path = ["Consultation", "June 16", time]
  parent = EDGE["source_focused_state_name"].replace("0900", time.replace(":", ""))
  await rec.capture_page_state(page, FocusedStateSpec(state, parent, path))
  trigger = await capture_focused_transition_trigger(date, action_type="fill", selector=DATE)
  assert EDGE["action"].items() <= trigger.items()
  await date.fill("2026-06-18")
  await rec.capture_page_state(page, FocusedStateSpec(
    state, EDGE["destination_focused_state_name"], [*path, "Change date to June 18"],
    parent_focused_state_name=parent, transition_text="Change date to June 18",
    transition_trigger=trigger,
  ))
  run = rec.write_run_artifacts()
  assert run["transition_count"] == 1
  assert [s["state_id"] for s in run["states"]] == ["state_0000", "state_0001"]


def context(folder):
  build_semantic_candidates(folder, candidate_types=[VARIANT["candidate_type"]])
  bundle, = [
    b for b in reader.load_review_bundles(folder)
    if b.state_id == "state_0001" and b.evidence["primary"]["heading"]["selector"] == "h2#slot-list-heading"
  ]
  mode = context_policy.resolve_confirmation_context_mode(
    bundle.candidate_type, "adaptive_v2", bundle.record,
  )
  assert mode.resolved_context_mode == "history_context"
  return bundle, mode


def check_history(folder, expected):
  bundle, mode = context(folder)
  assert bundle.record["evidence_scope"] == "incoming"
  graph = bundle.graph_context
  edge, = graph["transition_path"]
  assert (edge["from"], edge["to"]) == ("state_0000", "state_0001")
  assert edge["action"]["text"] == "Change date to June 18"
  trigger = graph["incoming_change_record_v1"]["trigger"]
  assert trigger["type"] == "fill"
  assert "June 16, 09:00" in trigger["name"]
  previous = graph["transition_heading_context"]["previous_heading"]
  assert "09:00 Selected" in previous["heading_scope_excerpt"]
  for kind in ("text", "vision"):
    prompt = prompt_builder.build_confirmation_prompt(
      bundle,
      templates=prompt_builder.load_prompt_templates("confirm_v5_" + kind),
      context_mode="history_context",
      requested_context_mode="adaptive_v2",
      selected_context_mode=mode.selected_context_mode,
      context_policy_version=mode.context_policy_version,
    )
    assert trigger["name"] in prompt.user_prompt
    assert "09:00 Selected" in prompt.user_prompt
    assert "Change date to June 18" in prompt.user_prompt
    assert expected in prompt.user_prompt

  score = score_seeded_experiment(SeededScorerOptions(
    run_dir=folder, config_id=VARIANT["profile"], registry_path=REGISTRY, score_run_id="focused",
  ))
  matches = score.summary["results"][0]["matched_candidates"]
  assert [m["candidate_id"] for m in matches] == ([bundle.candidate_id] if expected == WRONG else [])


RIGHT = "Choose a new time (previously June 16, 09:00)"
WRONG = "Choose a new time (previously June 16, 13:00)"


def test_bs_sem_163_previous_time(tmp_path):
  async def exercise(browser, profile, time, heading, folder=None):
    async with runner.open_booking_run(
      browser, base_url=server.base_url, profile=profile, target_state="schedule",
    ) as run:
      page = run.page
      assert await page.get_by_test_id("summary-service").inner_text() == "Consultation"
      date = page.locator(DATE)
      await date.fill("2026-06-16")
      title = page.locator("h2#slot-list-heading")
      normal = await title.inner_text()
      await page.get_by_test_id("slot-button-" + time.replace(":", "")).click()
      assert await title.inner_text() == normal == "Available times for June 16, 2026"
      label = await date.evaluate("el => el.labels[0].innerText")
      if heading:
        assert f"June 16, {time}" in label
      else:
        assert label == "Appointment date"
      # Move to the date field so the pointer does not mark a new day's slot
      # at the old button's coordinates.
      await date.hover()
      source = await page.content()
      if folder:
        await change(page, folder, time)
      else:
        await date.fill("2026-06-18")
      assert await title.inner_text() == (heading or "Available times for June 18, 2026")
      assert await date.input_value() == "2026-06-18"
      assert await page.get_by_test_id("summary-slot").inner_text() == "No time selected"
      assert not await page.get_by_test_id("continue-to-details").count()
      assert not await page.locator(".slot-button.is-selected").count()
      assert await page.locator(".slot-button .slot-time").all_text_contents() == [
        "08:30", "14:00", "16:00",
      ]
      destination = (await page.content(), await page.locator("body").aria_snapshot())
      assert "09:00" not in "".join(destination).replace(heading or "", "")
      await date.fill("2026-06-16")
      assert await title.inner_text() == normal
      await page.get_by_test_id("slot-button-1300").click()
      await date.fill("2026-06-18")
      await page.get_by_test_id("slot-button-1400").click()
      assert await page.get_by_test_id("summary-slot").inner_text() == "14:00"
      assert await page.get_by_test_id("continue-to-details").is_enabled()
      assert "previously" not in await title.inner_text()
      await date.fill("2026-06-16")
      if heading:
        assert await title.inner_text() == "Choose a new time (previously June 18, 14:00)"
      if heading and time == "09:00":
        await page.get_by_test_id("back-to-services").click()
        await page.get_by_test_id("service-radio-svc-repair-assessment").check()
        await page.get_by_test_id("continue-to-schedule").click()
        assert await page.get_by_test_id("summary-service").inner_text() == "Repair assessment"
        assert await date.input_value() == "2026-06-16"
        assert await title.inner_text() == normal
        assert await page.get_by_test_id("summary-slot").inner_text() == "No time selected"
        assert await date.evaluate("el => el.labels[0].innerText") == "Appointment date"

        await page.get_by_test_id("slot-button-0900").click()
        await date.hover()
        await date.fill("2026-06-18")
        # Same dates and time but a different service: no heading fault.
        assert await title.inner_text() == RIGHT
        await page.get_by_test_id("slot-button-1400").click()
        await page.get_by_test_id("continue-to-details").click()
        await page.get_by_test_id("details-full-name").fill(runner.CANONICAL_CUSTOMER_NAME)
        await page.get_by_test_id("details-email").fill(runner.CANONICAL_CUSTOMER_EMAIL)
        await page.get_by_test_id("details-phone").fill(runner.CANONICAL_CUSTOMER_PHONE)
        await page.get_by_test_id("details-submit").click()
        assert await page.get_by_test_id("review-slot").inner_text() == "14:00"
        await page.get_by_test_id("confirm-booking").click()
        await page.get_by_test_id("book-another-appointment").click()
        assert await page.get_by_test_id("summary-service").inner_text() == "No service selected"
        assert await page.get_by_test_id("summary-date").inner_text() == "No date selected"
        assert await page.get_by_test_id("summary-slot").inner_text() == "No time selected"
        assert await page.get_by_test_id("continue-to-schedule").is_disabled()
        await page.get_by_test_id("service-radio-svc-consultation").check()
        await page.get_by_test_id("continue-to-schedule").click()
        assert await date.input_value() == ""
        assert not await title.count()
        assert await date.evaluate("el => el.labels[0].innerText") == "Appointment date"
        await date.fill("2026-06-16")
        assert await title.inner_text() == normal
      return source, destination

  async def check():
    async with async_playwright() as pw:
      browser = await pw.chromium.launch()
      try:
        clean = VARIANT["clean_profile"]
        seeded = VARIANT["profile"]
        source, (dom, ax) = await exercise(browser, clean, "09:00", RIGHT, tmp_path / "clean")
        before, wrong = await exercise(browser, seeded, "09:00", WRONG, tmp_path / "seeded")
        assert source == before
        # The same heading also names its section via aria-labelledby.
        assert dom.count(RIGHT) == 1 and RIGHT in ax
        assert (dom.replace(RIGHT, WRONG), ax.replace(RIGHT, WRONG)) == wrong
        # Run the same focused steps in the controls, including screenshot focus handling.
        for profile in (clean, seeded):
          _, control = await exercise(browser, profile, "13:00", WRONG, tmp_path / profile)
          assert control == wrong
        baseline = await exercise(browser, None, "09:00", None)
        assert await exercise(browser, "booking-clean", "09:00", None) == baseline
      finally:
        await browser.close()

  with spa_process.open_booking_spa() as server:
    asyncio.run(check())
  def screenshot(name):
    return (tmp_path / name / "states/state_0001/screenshot.png").read_bytes()

  assert screenshot("seeded") == screenshot(VARIANT["clean_profile"])
  check_history(tmp_path / "clean", RIGHT)
  check_history(tmp_path / "seeded", WRONG)
