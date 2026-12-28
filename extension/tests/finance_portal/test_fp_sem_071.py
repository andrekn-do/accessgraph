"""fp-sem-071: the receipt title contradicts the preceding Instant transfer review."""
from __future__ import annotations

import json

from playwright.async_api import expect

from extension.scripts.finance_portal.runner import fill_canonical_transfer
from extension.tests.finance_portal.helpers import (
  CLEAN, assert_registered, capture, open_finance_run, profile_for, registry_variant,
  run_async, saved_dom, score, tracker_row, trigger_for,
)

CASE = "fp-sem-071"
CASE_CLEAN = "finance-portal-fp-sem-071-clean"
INSTANT = "Instant transfer sent | Fennick Bank"
STANDARD = "Standard transfer sent | Fennick Bank"


def test_fp_sem_071_registration():
  assert_registered(CASE, "finance.page.transferSent", "instantTitle")
  variant = registry_variant(CASE)
  assert variant["clean_profile"] == CASE_CLEAN
  assert variant["graph_context_needed"] == "required"
  assert variant["transition_direction"] == "backward"
  row = tracker_row(CASE)
  assert row["status"] == "implemented" and row["violation_type"] == variant["candidate_type"]
  assert "graph-context: required" in row["notes"]
  assert variant["expected_state"] == {"benchmark_state_ids": ["FP-S005"], "routes": ["/transfer/sent"]}
  assert variant["mutation_targets"] == [
    {"subject": "finance.page.transferSent", "mutation_property": "document_title"}
  ]


def test_fp_sem_071_receipt_depends_on_submitted_speed(finance_spa, finance_browser, tmp_path):
  _, browser = finance_browser
  incoming = registry_variant(CASE)["expected_incoming_transition"]
  assert incoming["source_benchmark_state_ids"] == ["FP-S004"]
  assert incoming["destination_benchmark_state_ids"] == ["FP-S005"]

  async def exercise(profile, speed, title, run_dir=None):
    async with open_finance_run(
      browser, base_url=finance_spa.base_url, profile=profile, target_state="transfer",
    ) as run:
      page = run.page
      await fill_canonical_transfer(page)
      await page.get_by_test_id(f"speed-{speed}").check()
      await page.get_by_test_id("review-transfer").click()
      await page.wait_for_url("**/transfer/review")
      instant = speed == "instant"
      speed_text = "Instant (0.50 euro fee)" if instant else "Standard (1-2 days)"
      total = "500.50 euros" if instant else "500.00 euros"
      assert await page.get_by_test_id("summary-speed").inner_text() == speed_text
      assert await page.get_by_test_id("summary-amount").inner_text() == "500.00 euros"
      assert await page.get_by_test_id("total-to-pay").inner_text() == (
        f"Total to pay: {total}" + (" (including the 0.50 euro instant fee)" if instant else "")
      )
      assert await page.title() == "Review your transfer | Fennick Bank"
      path = ["Fill transfer form", f"Select {speed}", "Review transfer"]
      if run_dir is not None:
        recorder, source = await capture(
          page, run_dir, label=profile, state="transfer-review",
          focused_state_name="transfer-review-instant", action_path=path,
        )
      selector = '[data-testid="pay-button"]'
      pay = page.locator(selector)
      trigger = await trigger_for(pay, selector)
      # Only the two fp-sem-071 profiles name the speed on the button of an Instant transfer.
      case_profile = profile in (CASE_CLEAN, profile_for(CASE))
      assert trigger["accessible_name"] == ("Send instant transfer" if instant and case_profile else f"Pay {total}")
      await pay.click()
      await page.wait_for_url("**/transfer/sent")
      await expect(page).to_have_title(title)
      assert page.url.endswith("/transfer/sent")
      assert await page.locator("main h1").inner_text() == "Transfer sent"
      assert await page.get_by_test_id("sent-message").inner_text() == "500.00 euros sent to Jordan Weber."
      assert await page.get_by_test_id("sent-reference").inner_text() == "FB-2026-000481"
      assert await page.locator('[name="transfer-speed"], [data-testid="summary-speed"]').count() == 0
      if run_dir is not None:
        _, destination = await capture(
          page, run_dir, label=profile, state="transfer-sent", focused_state_name="transfer-sent",
          action_path=[*path, trigger["accessible_name"]], recorder=recorder,
          parent="transfer-review-instant", transition_text=trigger["accessible_name"], trigger=trigger,
        )
        manifest = recorder.write_run_artifacts()
        assert manifest["transition_count"] == 1
        edge, = json.loads((run_dir / "transitions.json").read_bytes())
        assert (edge["from"], edge["to"]) == (source.state_id, destination.state_id)
        assert edge["action"]["primary_trigger"] == trigger
        assert incoming["action"].items() <= trigger.items()
        assert speed_text in saved_dom(run_dir, source.state_id)
        states = manifest["states"]
        assert [s["benchmark_state_id"] for s in states] == ["FP-S004", "FP-S005"]
        assert [s["focused_state_name"] for s in states] == [
          incoming["source_focused_state_name"], incoming["destination_focused_state_name"],
        ]
        assert states[1]["parent_state_id"] == source.state_id
      receipt = (await page.content(), await page.locator("body").aria_snapshot())
      # Confirmation replaces Review in history. The actual draft still owns the chosen speed.
      await page.go_back()
      await page.wait_for_url("**/transfer")
      assert await page.get_by_test_id(f"speed-{speed}").is_checked()
      return receipt

  def run(profile, speed, title, folder=None):
    return run_async(finance_browser, exercise(profile, speed, title, folder))

  clean = run(CASE_CLEAN, "instant", INSTANT, tmp_path / "clean")
  seeded = run(profile_for(CASE), "instant", STANDARD, tmp_path / "seeded")
  standard = run(CASE_CLEAN, "standard", STANDARD)
  assert run(profile_for(CASE), "standard", STANDARD) == standard == seeded
  # Neither the ordinary app nor another benchmark profile gets the speed feature.
  for profile in (None, CLEAN, profile_for("fp-sem-010")):
    for speed in ("instant", "standard"):
      baseline = run(profile, speed, "Transfer sent | Fennick Bank")
      assert baseline[1] == clean[1]
  # The existing failure mutation still applies on an Instant transfer.
  failed = run(profile_for("fp-sem-016"), "instant", "Transfer failed | Fennick Bank")
  assert failed[1] == clean[1]
  assert clean[0].count(f"<title>{INSTANT}</title>") == 1
  assert clean[0].replace(f"<title>{INSTANT}</title>", f"<title>{STANDARD}</title>") == seeded[0]
  assert clean[1] == seeded[1]
  assert saved_dom(tmp_path / "clean") == saved_dom(tmp_path / "seeded")
  assert saved_dom(tmp_path / "clean", "state_0001").replace(
    f"<title>{INSTANT}</title>", f"<title>{STANDARD}</title>",
  ) == saved_dom(tmp_path / "seeded", "state_0001")
  assert score(tmp_path / "clean", CASE, "clean") == (0, 0)
  assert score(tmp_path / "seeded", CASE, "seeded") == (1, 1)
