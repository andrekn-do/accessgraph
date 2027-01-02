"""One advance from Question 1, not the unanswered form, establishes the position."""

from playwright.async_api import expect

from src.analysis.confirmation import context_policy, prompt_builder, reader

from .helpers import (  # noqa: F401
  CLEAN, build_candidates, capture_transition, course_browser, course_spa,
  open_course_portal_run, registry_variant, resolve_profile, run_async, score,
)

CASE = "cp-sem-078"
SEED = f"course-portal-{CASE}"
PAIR = f"{SEED}-clean"
FIRST = "Question 1 of 3"
SECOND = "Question 2 of 3"
LAST = "Question 3 of 3"


def test_registration():
  variant = registry_variant(CASE)
  assert variant["clean_profile"] == PAIR and variant["profile"] == SEED
  assert resolve_profile(PAIR)["effects"] == {}
  assert resolve_profile(SEED) == {
    "seeds": [CASE], "owners": [SEED],
    "effects": {"course.dataAnalysis.quizPosition": {"text": LAST}},
    "testIds": {"course.dataAnalysis.quizPosition": "quiz-position"},
  }


async def save(page, option):
  await page.get_by_role("radio", name=option, exact=True).check()
  await page.get_by_role("button", name="Save answer").click()


def test_quiz_progression_and_history(course_spa, course_browser, tmp_path):
  _, browser = course_browser
  edge = registry_variant(CASE)["expected_incoming_transition"]

  async def exercise(profile, title, folder):
    async with open_course_portal_run(
      browser, base_url=course_spa.base_url, profile=profile, target_state="course",
    ) as run:
      page = run.page
      await page.get_by_test_id("start-quiz").click()
      heading = page.get_by_test_id("quiz-position")
      await expect(heading).to_have_text(FIRST)
      url = page.url
      await save(page, "At zero")
      source = await page.content()

      async def settled():
        await expect(heading).to_have_text(title)
        await expect(heading).to_be_focused()
        await expect(page.get_by_text("Mean", exact=True)).to_be_visible()

      await capture_transition(
        page, folder, source_name=edge["source_focused_state_name"],
        source_selectors=['#quiz-option-1:checked', '[data-testid="quiz-next"]'],
        trigger_testid="quiz-next", action_text="Next question",
        destination_name=edge["destination_focused_state_name"], wait_for=settled,
      )
      assert page.url == url
      assert await page.locator("input:checked").count() == 0
      destination = await page.content(), await page.locator("body").aria_snapshot()
      await save(page, "Mean")
      await page.get_by_test_id("quiz-next").click()
      await expect(heading).to_have_text(LAST)
      await expect(page.locator("legend")).to_have_text("What is the median of 2, 4 and 9?")
      await expect(page.locator("fieldset label")).to_have_text(["2", "5", "4"])
      await save(page, "4")
      await expect(page.locator(".form-message")).to_have_text("Quiz complete. Score: 3 of 3.")
      return source, destination

  source, clean = run_async(course_browser, exercise(PAIR, SECOND, tmp_path / "clean"))
  other, seeded = run_async(course_browser, exercise(SEED, LAST, tmp_path / "seeded"))
  assert source == other
  for original, changed in zip(clean, seeded):
    assert original.count(SECOND) == 1
    assert original.replace(SECOND, LAST) == changed
    assert FIRST not in changed and SECOND not in changed

  for label, expected in (("clean", 0), ("seeded", 1)):
    folder = tmp_path / label
    build_candidates(folder, "heading-not-descriptive")
    bundle, = [b for b in reader.load_review_bundles(folder)
               if b.state_id == "state_0001" and b.evidence["primary"]["heading"]["text"] in (SECOND, LAST)]
    assert bundle.record["evidence_scope"] == "incoming"
    graph = bundle.graph_context
    incoming, = graph["transition_path"]
    assert (incoming["from"], incoming["to"]) == ("state_0000", "state_0001")
    assert incoming["action"]["text"] == "Next question"
    trigger = graph["incoming_change_record_v1"]["trigger"]
    assert trigger["name"] == "Next question"
    assert graph["transition_heading_context"]["previous_heading"]["visible_text"] == FIRST
    mode = context_policy.resolve_confirmation_context_mode(bundle.candidate_type, "adaptive_v2", bundle.record)
    assert mode.resolved_context_mode == "history_context"
    for kind in ("text", "vision"):
      prompt = prompt_builder.build_confirmation_prompt(
        bundle, templates=prompt_builder.load_prompt_templates("confirm_v5_" + kind),
        context_mode="history_context", requested_context_mode="adaptive_v2",
        selected_context_mode=mode.selected_context_mode,
        context_policy_version=mode.context_policy_version,
      )
      assert FIRST in prompt.user_prompt and trigger["name"] in prompt.user_prompt
    matches = score(folder, config_id=SEED, label=label, expected=expected)
    assert [m["candidate_id"] for m in matches] == ([bundle.candidate_id] if expected else [])


def test_incorrect_answer_score(course_spa, course_browser):
  _, browser = course_browser

  async def exercise():
    async with open_course_portal_run(
      browser, base_url=course_spa.base_url, profile=SEED, target_state="quiz-1",
    ) as run:
      page = run.page
      for answer in ("At zero", "Median"):  # Mean is correct for the second question.
        await save(page, answer)
        await page.get_by_test_id("quiz-next").click()
      await save(page, "4")
      await expect(page.locator(".form-message")).to_have_text("Quiz complete. Score: 2 of 3.")

  run_async(course_browser, exercise())


def test_existing_quiz_profiles(course_spa, course_browser):
  _, browser = course_browser

  async def exercise():
    for profile in (None, CLEAN, "course-portal-cp-sem-074"):
      async with open_course_portal_run(
        browser, base_url=course_spa.base_url, profile=profile, target_state="course",
      ) as run:
        page = run.page
        await page.get_by_test_id("start-quiz").click()
        await save(page, "At zero")
        await expect(page.locator(".form-message")).to_have_text("Answer saved.")
        await expect(page.get_by_test_id("quiz-position")).to_have_count(0)
        await expect(page.get_by_test_id("quiz-next")).to_have_count(0)

  run_async(course_browser, exercise())
