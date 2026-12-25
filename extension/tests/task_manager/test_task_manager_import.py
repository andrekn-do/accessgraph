from __future__ import annotations

import asyncio
import csv
import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from extension.scripts.task_manager.runner import (
  DEFERRED_BENCHMARK_STATE_IDS,
  STATE_DEFINITIONS,
  STATE_SETUP,
  TASK_MANAGER_CLEAN_PROFILE,
  TaskManagerRunnerError,
  open_task_manager_run,
)


REPO_ROOT = Path(__file__).resolve().parents[3]
APP_DIR = REPO_ROOT / "extension" / "apps" / "task-manager"
PROVENANCE_PATH = APP_DIR / "import-provenance.json"
PROFILE_MODULE = APP_DIR / "src" / "utils" / "semanticVariants.js"
SEEDS_MODULE = APP_DIR / "src" / "benchmark" / "seeds.js"
ADAPTED_IMPORTED_FILES = {
  "index.html",
  "src/App.jsx",
  "src/components/TaskDialog.jsx",
  "src/components/DeleteDialog.jsx",
  "src/components/FilterNav.jsx",
  "src/components/TaskItem.jsx",
  "src/components/TaskList.jsx",
  "src/styles.css",  # Delete modal must not show inactive task-list hover cues.
  "src/utils/semanticVariants.js",
}


def _sha256(path: Path) -> str:
  return hashlib.sha256(path.read_bytes()).hexdigest()


def _resolve_profile(profile: str | None) -> dict[str, object]:
  script = """
const [moduleUrl, profileJson] = process.argv.slice(1);
globalThis.window = { __ACCESSGRAPH_SEMANTIC_PROFILE__: JSON.parse(profileJson) };
const module = await import(moduleUrl);
const first = module.getActiveSemanticSeeds();
const second = module.getActiveSemanticSeeds();
let mutationRejected = false;
try {
  first.push("unexpected");
} catch {
  mutationRejected = true;
}
console.log(JSON.stringify({
  profiles: Object.values(module.TASK_MANAGER_SEMANTIC_PROFILES),
  seeds: first,
  samePublication: first === second,
  frozen: Object.isFrozen(first),
  mutationRejected,
}));
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      PROFILE_MODULE.as_uri(),
      json.dumps(profile),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  return json.loads(result.stdout)


def test_imported_source_matches_pinned_inventory() -> None:
  provenance = json.loads(PROVENANCE_PATH.read_text(encoding="utf-8"))
  assert provenance["source_revision"] == "fe901cc26586563bbd33ccbb2a7891144cb14675"
  assert provenance["source_subtree"] == "8b343c6e6efd0c7088372784598061ef840225f8"
  assert provenance["imported_file_count"] == 20

  files = provenance["files"]
  assert len(files) == 20
  assert len({entry["path"] for entry in files}) == 20
  for entry in files:
    imported = APP_DIR / entry["path"]
    assert imported.is_file(), entry["path"]
    if entry["path"] not in ADAPTED_IMPORTED_FILES:
      assert _sha256(imported) == entry["sha256"], entry["path"]


def test_historical_resolver_and_phase_a_clean_contract() -> None:
  clean = _resolve_profile(None)
  unknown = _resolve_profile("task-manager-clean")
  independent_101 = _resolve_profile("task-manager-tm-sem-101")
  independent_102 = _resolve_profile("task-manager-tm-sem-102")
  independent_010 = _resolve_profile("task-manager-tm-sem-010")
  independent_107 = _resolve_profile("task-manager-tm-sem-107")
  independent_109 = _resolve_profile("task-manager-tm-sem-109")
  independent_103 = _resolve_profile("task-manager-tm-sem-103")
  independent_112 = _resolve_profile("task-manager-tm-sem-112")
  independent_014 = _resolve_profile("task-manager-tm-sem-014")
  independent_113 = _resolve_profile("task-manager-tm-sem-113")
  independent_005 = _resolve_profile("task-manager-tm-sem-005")
  independent_104 = _resolve_profile("task-manager-tm-sem-104")
  independent_110 = _resolve_profile("task-manager-tm-sem-110")
  independent_111 = _resolve_profile("task-manager-tm-sem-111")
  independent_004 = _resolve_profile("task-manager-tm-sem-004")
  independent_006 = _resolve_profile("task-manager-tm-sem-006")
  independent_114 = _resolve_profile("task-manager-tm-sem-114")
  independent_015 = _resolve_profile("task-manager-tm-sem-015")
  independent_115 = _resolve_profile("task-manager-tm-sem-115")
  evaluation = _resolve_profile("task-manager-evaluation-v1")

  assert len(clean["profiles"]) == 9
  assert clean["seeds"] == []
  assert unknown["seeds"] == []
  assert independent_101["seeds"] == ["tm-sem-101"]
  assert independent_102["seeds"] == ["tm-sem-102"]
  assert independent_010["seeds"] == ["tm-sem-010"]
  assert independent_107["seeds"] == ["tm-sem-107"]
  assert independent_109["seeds"] == ["tm-sem-109"]
  assert independent_103["seeds"] == ["tm-sem-103"]
  assert independent_112["seeds"] == ["tm-sem-112"]
  assert independent_014["seeds"] == ["tm-sem-014"]
  assert independent_113["seeds"] == ["tm-sem-113"]
  assert independent_005["seeds"] == ["tm-sem-005"]
  assert independent_104["seeds"] == ["tm-sem-104"]
  assert independent_110["seeds"] == ["tm-sem-110"]
  assert independent_111["seeds"] == ["tm-sem-111"]
  assert independent_004["seeds"] == ["tm-sem-004"]
  assert independent_006["seeds"] == ["tm-sem-006"]
  assert independent_114["seeds"] == ["tm-sem-114"]
  assert independent_015["seeds"] == ["tm-sem-015"]
  assert independent_115["seeds"] == ["tm-sem-115"]
  assert len(evaluation["seeds"]) == 9
  assert "tm-sem-101-create-dialog-save-name-delete" in evaluation["seeds"]
  for result in (
    clean, unknown, independent_101, independent_102, independent_010,
    independent_107, independent_109, independent_103, independent_112,
    independent_014, independent_113, independent_005, independent_104,
    independent_110,
    independent_111,
    independent_004,
    independent_006,
    independent_114,
    independent_015,
    independent_115,
    evaluation,
  ):
    assert result["samePublication"] is True
    assert result["frozen"] is True
    assert result["mutationRejected"] is True
  assert TASK_MANAGER_CLEAN_PROFILE is None


def test_tm_sem_104_historical_seed_alias_resolves_to_generic_seed() -> None:
  script = """
const module = await import(process.argv[1]);
console.log(JSON.stringify(module.selectTaskManagerBenchmarkSeedIds([
  "tm-sem-104-edit-dialog-heading-create-task",
])));
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      SEEDS_MODULE.as_uri(),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  assert json.loads(result.stdout) == ["tm-sem-104"]


def test_tm_sem_004_historical_seed_alias_resolves_to_generic_seed() -> None:
  script = """
const module = await import(process.argv[1]);
console.log(JSON.stringify(module.selectTaskManagerBenchmarkSeedIds([
  "tm-sem-004-all-created-title-stale-completed",
])))
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      SEEDS_MODULE.as_uri(),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  assert json.loads(result.stdout) == ["tm-sem-004"]


def test_tm_sem_006_historical_seed_alias_resolves_to_generic_seed() -> None:
  script = """
const module = await import(process.argv[1]);
console.log(JSON.stringify(module.selectTaskManagerBenchmarkSeedIds([
  "tm-sem-006-completed-empty-title-stale-delete-archive-notes",
])))
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      SEEDS_MODULE.as_uri(),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  assert json.loads(result.stdout) == ["tm-sem-006"]


def test_tm_sem_015_historical_seed_alias_resolves_to_generic_seed() -> None:
  script = """
const module = await import(process.argv[1]);
console.log(JSON.stringify(module.selectTaskManagerBenchmarkSeedIds([
  "tm-sem-015-delete-dialog-confirm-label-save-changes",
])))
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      SEEDS_MODULE.as_uri(),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  assert json.loads(result.stdout) == ["tm-sem-015"]


def test_active_seed_publication_rejects_a_contradictory_second_value() -> None:
  script = """
const moduleUrl = process.argv[1];
globalThis.window = { __ACCESSGRAPH_SEMANTIC_PROFILE__: null };
const module = await import(moduleUrl);
const first = module.getActiveSemanticSeeds();
window.__ACCESSGRAPH_SEMANTIC_PROFILE__ = "task-manager-tm-sem-101";
let error = null;
try {
  module.getActiveSemanticSeeds();
} catch (caught) {
  error = caught.message;
}
console.log(JSON.stringify({ first, error }));
"""
  result = subprocess.run(
    [
      "node",
      "--input-type=module",
      "-e",
      script,
      PROFILE_MODULE.as_uri(),
    ],
    cwd=APP_DIR,
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
  )
  observed = json.loads(result.stdout)
  assert observed == {
    "first": [],
    "error": "Task Manager active seeds were already published differently.",
  }


@pytest.mark.parametrize("profile", ["task-manager-clean", "task-manager-evaluation-v1", 101])
def test_runner_rejects_unsupported_profiles(profile) -> None:
  async def enter_invalid_profile() -> None:
    async with open_task_manager_run(
      object(),  # type: ignore[arg-type]
      base_url="http://127.0.0.1:1",
      profile=profile,
    ):
      raise AssertionError("unsupported profile was accepted")

  with pytest.raises(TaskManagerRunnerError, match="Unsupported Task Manager development profile"):
    asyncio.run(enter_invalid_profile())


def test_canonical_state_inventory_preserves_shared_route_identities() -> None:
  assert STATE_DEFINITIONS.keys() == STATE_SETUP.keys()
  assert not {
    state.benchmark_state_id for state in STATE_DEFINITIONS.values()
  } & DEFERRED_BENCHMARK_STATE_IDS
  assert STATE_DEFINITIONS["create-validation"].benchmark_state_id == "TM-S4"
  assert STATE_DEFINITIONS["create-success"].benchmark_state_id == "TM-S6"
  assert STATE_DEFINITIONS["active-before-completion"].benchmark_state_id == "TM-S10-PRE"
  assert STATE_DEFINITIONS["active-after-completion"].benchmark_state_id == "TM-S10"
  assert STATE_DEFINITIONS["edit-dialog"].benchmark_state_id == "TM-S7"
  assert STATE_DEFINITIONS["edit-dialog-evaluation"].benchmark_state_id == "TM-S15"
  assert STATE_DEFINITIONS["edit-dialog"].route == STATE_DEFINITIONS["edit-dialog-evaluation"].route
  assert STATE_DEFINITIONS["active-before-completion"].route == STATE_DEFINITIONS["active-after-completion"].route


def test_development_tracker_inventory_includes_task_manager_cases() -> None:
  rows: list[dict[str, str]] = []
  for tracker in (
    REPO_ROOT / "benchmarks" / "case-tracker.csv",
    REPO_ROOT / "extension" / "benchmarks" / "case-tracker-extension.csv",
  ):
    with tracker.open(encoding="utf-8-sig", newline="") as handle:
      rows.extend(csv.DictReader(handle))
  assert len(rows) == 380
  assert sum(row["status"] == "implemented" for row in rows) == 356
  task_rows = [row for row in rows if row["app"] == "task-manager"]
  assert [row["case_id"] for row in task_rows] == [
    "tm-sem-101", "tm-sem-102", "tm-sem-010", "tm-sem-107", "tm-sem-109",
    "tm-sem-103", "tm-sem-112", "tm-sem-014", "tm-sem-113", "tm-sem-005",
    "tm-sem-104", "tm-sem-110", "tm-sem-111", "tm-sem-004", "tm-sem-006",
    "tm-sem-114",
    "tm-sem-015",
    "tm-sem-115",
  ]
