"""fp-sem-072: the selected format is established by the incoming export action."""
from __future__ import annotations

import json

from playwright.async_api import expect

from extension.tests.finance_portal.helpers import (
  CLEAN, assert_registered, capture, open_finance_run, profile_for, registry_variant,
  run_async, saved_dom, score, tracker_row, trigger_for,
)

CASE = "fp-sem-072"
CASE_CLEAN = "finance-portal-fp-sem-072-clean"


def test_fp_sem_072_registration():
  assert_registered(CASE, "finance.transactions.exportHeading", "text")
  variant = registry_variant(CASE)
  assert variant["clean_profile"] == CASE_CLEAN
  assert variant["graph_context_needed"] == "required"
  assert variant["transition_direction"] == "backward"
  assert variant["expected_state"] == {"benchmark_state_ids": ["FP-S002"], "routes": ["/transactions"]}
  assert variant["mutation_targets"] == [{"subject": "finance.transactions.exportHeading", "mutation_property": "text"}]
  row = tracker_row(CASE)
  assert row["status"] == "implemented" and row["violation_type"] == variant["candidate_type"]
  assert "graph-context: required" in row["notes"]


def test_fp_sem_072_export_selection_and_configuration(finance_spa, finance_browser, tmp_path, monkeypatch):
  _, browser = finance_browser
  incoming = registry_variant(CASE)["expected_incoming_transition"]
  source_name = incoming["source_focused_state_name"]
  destination_name = incoming["destination_focused_state_name"]
  assert source_name != destination_name

  async def exercise(profile, selected, heading, run_dir=None):
    async with open_finance_run(
      browser, base_url=finance_spa.base_url, profile=profile, target_state="transactions",
    ) as run:
      page = run.page
      # Playwright's default caret hiding can leave empty styles on the source inputs.
      screenshot = page.screenshot

      async def preserve_caret(**options):
        return await screenshot(**{**options, "caret": "initial"})

      monkeypatch.setattr(page, "screenshot", preserve_caret)
      url = page.url
      await page.get_by_test_id("export-options").click()
      panel = page.get_by_test_id("export-panel")
      path = ["Open Transactions", "Export options"]
      if run_dir is not None:
        choices = await page.content()
        recorder, source = await capture(
          page, run_dir, label=profile, state="transactions", focused_state_name=source_name, action_path=path,
        )
        assert await page.content() == choices
        selector = incoming["action"]["selector"]
        trigger = await trigger_for(page.locator(selector), selector)
        assert incoming["action"].items() <= trigger.items()
        assert trigger["accessible_name"] == "Export as CSV"
      choice = panel.get_by_role("button", name=f"Export as {selected}", exact=True)
      await expect(choice).to_be_visible()
      await choice.click()
      await expect(panel.get_by_role("heading", level=2)).to_have_accessible_name(heading)
      filename = panel.get_by_role("textbox", name="Filename")
      await expect(filename).to_be_focused()
      assert await filename.input_value() == "transactions"
      assert page.url == url
      assert await panel.get_by_role("button").all_text_contents() == ["Back", "Prepare export"]
      form = (await page.content(), await page.locator("body").aria_snapshot())
      if run_dir is not None:
        _, destination = await capture(
          page, run_dir, label=profile, state="transactions", focused_state_name=destination_name,
          action_path=[*path, trigger["accessible_name"]], recorder=recorder, parent=source_name,
          transition_text=trigger["accessible_name"], trigger=trigger,
        )
        states = recorder.write_run_artifacts()["states"]
        edge, = json.loads((run_dir / "transitions.json").read_bytes())
        assert (edge["from"], edge["to"]) == (source.state_id, destination.state_id)
        assert edge["action"]["primary_trigger"] == trigger
        assert [s["benchmark_state_id"] for s in states] == ["FP-S002", "FP-S002"]
        assert [s["focused_state_name"] for s in states] == [source_name, destination_name]
        assert states[1]["parent_state_id"] == source.state_id
        assert await page.content() == form[0]
      prepare = panel.get_by_role("button", name="Prepare export")
      for invalid in ("", "   ", "report.pdf", "dir/file", r"dir\file"):
        await filename.fill(invalid)
        await prepare.click()
        assert await filename.evaluate("field => !field.validity.valid")
      await filename.fill(" Monthly report ")
      await prepare.click()
      await expect(panel.get_by_role("status")).to_have_text(
        f"{selected} export prepared. Monthly report.{selected.lower()}"
      )
      await expect(choice).to_be_focused()
      # Starting another export clears the previous result. Back never prepares a file.
      other = "PDF" if selected == "CSV" else "CSV"
      alternate = panel.get_by_role("button", name=f"Export as {other}", exact=True)
      await alternate.click()
      assert "Monthly report" not in await page.content()
      await panel.get_by_role("button", name="Back").click()
      await expect(alternate).to_be_focused()
      await expect(panel.get_by_role("status")).to_be_empty()
      assert page.url == url
      return form

  def run(profile, selected, heading, folder=None):
    return run_async(finance_browser, exercise(profile, selected, heading, folder))

  clean = run(CASE_CLEAN, "CSV", "CSV export options", tmp_path / "clean")
  seeded = run(profile_for(CASE), "CSV", "PDF export options", tmp_path / "seeded")
  pdf = run(CASE_CLEAN, "PDF", "PDF export options")
  assert run(profile_for(CASE), "PDF", "PDF export options") == pdf == seeded
  assert clean[0].count("CSV export options") == 1
  assert "CSV" not in seeded[0] and "CSV" not in seeded[1]
  assert clean[0].replace("CSV export options", "PDF export options") == seeded[0]
  assert clean[1].replace("CSV export options", "PDF export options") == seeded[1]
  assert saved_dom(tmp_path / "clean") == saved_dom(tmp_path / "seeded")
  assert saved_dom(tmp_path / "clean", "state_0001").replace(
    "CSV export options", "PDF export options",
  ) == saved_dom(tmp_path / "seeded", "state_0001")
  assert score(tmp_path / "clean", CASE, "clean") == (0, 0)
  assert score(tmp_path / "seeded", CASE, "seeded") == (1, 1)


def test_other_profiles_still_prepare_exports_immediately(finance_spa, finance_browser):
  _, browser = finance_browser

  async def exercise(profile):
    async with open_finance_run(
      browser, base_url=finance_spa.base_url, profile=profile, target_state="transactions",
    ) as run:
      page = run.page
      await page.get_by_test_id("export-options").click()
      panel = page.get_by_test_id("export-panel")
      for fmt in ("CSV", "PDF"):
        await panel.get_by_role("button", name=f"Export as {fmt}", exact=True).click()
        await expect(panel.get_by_role("status")).to_have_text(f"{fmt} export prepared.")
        await expect(panel.get_by_role("heading", level=2)).to_have_text("Export options")
        assert await panel.locator("form").count() == 0

  for profile in (None, CLEAN, profile_for("fp-sem-010"), profile_for("fp-sem-016"),
                  "finance-portal-fp-sem-071-clean", profile_for("fp-sem-071")):
    run_async(finance_browser, exercise(profile))
