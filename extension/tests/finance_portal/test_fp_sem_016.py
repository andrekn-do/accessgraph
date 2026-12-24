"""fp-sem-016: successful transfer page is titled Transfer failed (page-title-not-descriptive)."""
from __future__ import annotations

from extension.tests.finance_portal.helpers import (
  CLEAN,
  acquire,
  assert_registered,
  check_single_fault,
  profile_for,
  registry_variant,
  run_async,
  score,
  score_counterfactual,
)

CASE = "fp-sem-016"


async def inspect(page):
  return {
    "title": await page.title(),
    "h1": await page.locator("main h1").inner_text(),
    "message": await page.get_by_test_id("sent-message").inner_text(),
    "reference": await page.get_by_test_id("sent-reference").inner_text(),
  }


def test_fp_sem_016_is_registered_as_post_interaction_case():
  assert_registered(CASE, "finance.page.transferSent", "title")
  variant = registry_variant(CASE)
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"benchmark_state_ids": ["FP-S005"], "routes": ["/transfer/sent"]}


def test_fp_sem_016_only_seeded_title_is_recovered(finance_spa, finance_browser, tmp_path):
  runs = {label: tmp_path / label for label in ("clean", "seeded", "seeded-review")}
  seen = {}
  for label, profile, state in (
    ("clean", CLEAN, "transfer-sent"),
    ("seeded", profile_for(CASE), "transfer-sent"),
    ("seeded-review", profile_for(CASE), "transfer-review"),
  ):
    seen[label] = run_async(finance_browser, acquire(
      finance_browser, finance_spa.base_url, runs[label], profile=profile, state=state,
      focused_state_name=state, action_path=["fill transfer form", "Review transfer", "Pay 500.00 euros"][: 3 if state == "transfer-sent" else 2],
      inspect=inspect if state == "transfer-sent" else None,
    ))

  sent = {"h1": "Transfer sent", "message": "500.00 euros sent to Jordan Weber.", "reference": "FB-2026-000481"}
  assert seen["clean"] == {"title": "Standard transfer sent | Fennick Bank", **sent}
  assert seen["seeded"] == {"title": "Transfer failed | Fennick Bank", **sent}

  assert score(runs["clean"], CASE, "clean") == (0, 0)
  assert score(runs["seeded"], CASE, "seeded") == (1, 1)
  # The review step before confirming keeps its own correct title.
  assert score(runs["seeded-review"], CASE, "review") == (0, 0)
  # Counterfactual: the seeded title expected on the review route does not match the sent page.
  assert score_counterfactual(runs["seeded"], CASE, "wrong-route", tmp_path, lambda v: v["expected_state"].update(
    benchmark_state_ids=["FP-S004"], routes=["/transfer/review"])) == (0, 0)
  check_single_fault(runs["clean"], runs["seeded"], "FP-S005", allow=("title",))
