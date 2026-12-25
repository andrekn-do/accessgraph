"""Run with python -B from a fresh LF export. No acquisition, confirmation calls or dataset edits."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

if not __debug__:
    raise RuntimeError("Do not disable verification assertions")
cfg = Path(__file__).resolve().parent
repo = Path.cwd()
sys.path.insert(0, str(repo))
from eval import d1
from eval.freeze import verify_freeze

spec = json.loads((cfg / "evaluation-handoff.json").read_bytes())
source = Path(sys.argv[1]).resolve(strict=True)
assert verify_freeze(root=d1.ROOT, path=d1.ROOT / "eval/FREEZE.json") == spec["freeze_hash"]
assert d1.ROOT.resolve() == repo.resolve()
entries = (cfg / spec["inventory"]).read_text(encoding="utf-8").splitlines()
assert len(entries) == 105
for entry in entries:
    digest, rel = entry.split("  ", 1)
    assert hashlib.sha256((source / rel).read_bytes()).hexdigest() == digest, rel
scratch = repo / "finance-offline"
scratch.mkdir(exist_ok=False)
d1.ACCEPTED = cfg / spec["membership"]
d1.RUNS = scratch / "runs"
d1.RESULTS = scratch / "results"
assert set(d1.cases()) == {case["case_id"] for case in spec["cases"]} and len(d1.cases()) == 3
for case in spec["cases"]:
    for item in case["runs"].values():
        dst = scratch / item["evaluation"]
        original = source / item["capture"]
        shutil.copytree(original, dst)
        assert not (dst / "candidates").exists()
        for p in dst.rglob("*"):
            if p.is_file():
                assert (original / p.relative_to(dst)).read_bytes() == p.read_bytes()
d1.write_cases()
d1.link()
rows = list(map(json.loads, (d1.RESULTS / "links.jsonl").read_bytes().splitlines()))
checks = json.loads((cfg / "offline-link-review.json").read_bytes())["links"]
assert len(checks) == len(rows) == 6
for check in checks:
    row, = [l for l in rows if l["case_id"] == check["case_id"]]
    assert row["status"] == check["status"] and row["candidate_ids"] == [check["candidate_id"]]
    path = repo / row["run_dir"] / "candidates/candidates.jsonl"
    record, = [x for x in map(json.loads, path.read_bytes().splitlines()) if x["candidate_id"] in row["candidate_ids"]]
    assert record["state_id"] == check["state"] and record["candidate_type"] == check["type"]
    assert record["evidence_scope"] == check["scope"]
    assert (record["element_refs"][0]["selector"] if record["element_refs"] else "document.title") == check["selector"]
print("Six exact links. No confirmation calls.")
