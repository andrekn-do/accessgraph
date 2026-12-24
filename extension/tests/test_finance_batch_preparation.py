"""Finance preparation only: retained bytes, contracts and in-memory UI paths."""
import asyncio
import json

import pytest

from extension.scripts import backward_transition_capture as runner
from extension.tests.test_backward_transition_preparation import MemoryRecorder, _check_pair
from extension.tools.artifact_isolation import contract_from_dict


def test_finance_combined_preflight():
  plan = runner.load_finance_plan()
  runs = list(runner.finance_schedule(plan))
  assert len({name for name, *_ in runs}) == len(runs) == 8
  assert [case["kind"] for case in plan["cases"]] == ["recapture", "new", "new"]
  assert [name for name, _, _, control in runs if control] == [
    "counterfactuals/standard", "counterfactuals/pdf",
  ]
  for _, case, side, control in runs:
    if control:
      assert case["profiles"][side] == runner.finance.FINANCE_CLEAN_PROFILE
  result = runner.finance_preflight()
  assert len(result["cases"]) == 16
  assert list(result["cases"].values()).count("PASS") == 13


def test_finance_sources_are_unmodified_and_form_states_have_distinct_ids():
  _, instant, export = runner.load_finance_plan()["cases"]
  for case in (instant, export):
    contract = json.loads((runner.FINANCE_BATCH / case["contract"]).read_bytes())
    source, destination = contract["states"]
    assert source["clean_state"] != destination["clean_state"]
    assert not source["dom_differences"] and not source["ax_replacements"]
    assert contract["transition"]["clean"] == contract["transition"]["seeded"]
    assert len(destination["dom_differences"]) == 1
  assert source["expected_canonical_state"] == destination["expected_canonical_state"] == "FP-S002"


def test_finance_capture_rejects_dirty_source(tmp_path, monkeypatch):
  def reject(*args):
    raise RuntimeError("dirty preparation")

  monkeypatch.setattr(runner, "require_committed_source", reject)
  with pytest.raises(RuntimeError, match="dirty preparation"):
    runner.capture_finance_batch(tmp_path / "output", "a" * 40, "b" * 40)
  assert not list(tmp_path.iterdir())


def test_finance_registry_rejects_wrong_incoming_action():
  from extension.tests.finance_portal.helpers import registry_variant

  case = runner.load_finance_plan()["cases"][-1]
  entry = registry_variant(case["case_id"])
  entry["expected_incoming_transition"]["action"]["text"] = "Export as PDF"
  with pytest.raises(RuntimeError, match="incoming transition"):
    runner._check_finance_registry(case, entry)


def test_finance_eight_paths_in_memory(monkeypatch, tmp_path):
  from playwright.async_api import async_playwright

  plan = runner.load_finance_plan()

  async def exercise(url):
    async with async_playwright() as manager:
      browser = await manager.chromium.launch(headless=True)
      try:
        pairs = {}
        for relative, case, side, control in runner.finance_schedule(plan):
          spy = MemoryRecorder()
          monkeypatch.setattr(runner, "FocusedRunRecorder", lambda **kwargs: spy)
          await runner.capture_finance_case(browser, url, case, side, tmp_path / relative, control=control)
          states = spy.observed
          cid = case["case_id"]
          assert len(states) == len(case["state_sequence"])
          assert [s["record"].parent_state_id for s in states] == [None] + [
            s["record"].state_id for s in states[:-1]
          ]
          for state, spec in zip(states, case["state_sequence"]):
            observed = state["record"]
            assert (observed.state_id, observed.route, observed.benchmark_state_id) == (
              spec["clean_state"], spec["expected_route"], spec["expected_canonical_state"],
            )
          if control:
            seeded = pairs[cid]["seeded"]
            assert seeded[-1]["dom"] == states[-1]["dom"]
            assert seeded[-1]["ax"] == states[-1]["ax"]
            assert states[-1]["record"].parent_state_id == states[0]["record"].state_id
            if cid == "fp-sem-072":
              assert states[0]["dom"] == seeded[0]["dom"]
              assert states[-1]["spec"].transition_trigger["accessible_name"] == "Export as PDF"
            else:
              assert seeded[0]["dom"] != states[0]["dom"]
              assert states[-1]["spec"].transition_trigger["accessible_name"] == "Pay 500.00 euros"
          else:
            pair = pairs.setdefault(cid, {})
            pair[side] = states
            if side == "seeded":
              contract = contract_from_dict(json.loads((runner.FINANCE_BATCH / case["contract"]).read_bytes()))
              _check_pair(contract, pair["clean"], states)
      finally:
        await browser.close()

  with runner.open_finance_spa() as server:
    asyncio.run(exercise(server.base_url))
  assert not list(tmp_path.iterdir())
