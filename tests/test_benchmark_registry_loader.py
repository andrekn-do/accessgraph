from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import pytest

from src.analysis.evaluation.benchmark_registry import load_benchmark_registry
from src.analysis.evaluation.seeded_scorer import (
  _candidate_matches_expected_destination,
  _candidate_matches_expected_evidence,
  _candidate_route_matches,
  _element_matches_expected,
  _state_matches_expected_constraints,
)


REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = REPO_ROOT / "benchmarks" / "registry" / "benchmark-case-registry.json"

EXPECTED_FAMILY_COUNTS = {
  "autocomplete-purpose-mismatch": 15,
  "aria-state-mismatch": 17,
  "button-label-mismatch": 16,
  "error-message-mismatch": 13,
  "form-label-mismatch": 12,
  "heading-not-descriptive": 17,
  "image-alt-not-descriptive": 7,
  "landmark-purpose-mismatch": 13,
  "lang-mismatch": 10,
  "language-of-parts-mismatch": 9,
  "table-header-association-mismatch": 4,
  "link-text-mismatch": 13,
  "page-title-not-descriptive": 10,
  "widget-label-purpose-mismatch": 6,
  "video-captions-inaccurate": 1,
}

EXPECTED_VARIANT_IDS = [
  "bs-sem-112",
  "bs-sem-113",
  "bs-sem-114",
  "bs-sem-115",
  "bs-sem-116",
  "bs-sem-117",
  "bs-sem-118",
  "bs-sem-119",
  "bs-sem-120",
  "bs-sem-121",
  "bs-sem-122",
  "bs-sem-123",
  "bs-sem-124",
  "bs-sem-125",
  "bs-sem-126",
  "bs-sem-127",
  "bs-sem-128",
  "bs-sem-129",
  "bs-sem-130",
  "bs-sem-131",
  "bs-sem-132",
  "bs-sem-133",
  "bs-sem-134",
  "bs-sem-135",
  "bs-sem-136",
  "bs-sem-137",
  "bs-sem-138",
  "bs-sem-139",
  "bs-sem-140",
  "bs-sem-141",
  "bs-sem-142",
  "bs-sem-143",
  "bs-sem-144",
  "bs-sem-145",
  "bs-sem-147",
  "bs-sem-148",
  "bs-sem-149",
  "bs-sem-150",
  "bs-sem-151",
  "bs-sem-152",
  "bs-sem-153",
  "bs-sem-154",
  "bs-sem-155",
  "bs-sem-156",
  "bs-sem-157",
  "bs-sem-158",
  "bs-sem-159",
  "bs-sem-160",
  "bs-sem-161",
  "bs-sem-162",
  "bs-sem-163",
  "co-sem-001",
  "co-sem-002",
  "co-sem-006",
  "co-sem-007",
  "co-sem-008",
  "co-sem-009",
  "co-sem-010",
  "co-sem-011",
  "co-sem-012",
  "co-sem-013",
  "co-sem-014",
  "co-sem-015",
  "co-sem-016",
  "co-sem-017",
  "co-sem-018",
  "co-sem-019",
  "co-sem-020",
  "co-sem-021",
  "co-sem-023",
  "co-sem-024",
  "co-sem-027",
  "co-sem-028",
  "co-sem-029",
  "co-sem-031",
  "co-sem-032",
  "co-sem-035",
  "co-sem-036",
  "co-sem-037",
  "co-sem-038",
  "co-sem-041",
  "co-sem-042",
  "co-sem-044",
  "co-sem-045",
  "co-sem-047",
  "co-sem-052",
  "co-sem-053",
  "co-sem-054",
  "co-sem-055",
  "co-sem-056",
  "co-sem-058",
  "co-sem-059",
  "co-sem-060",
  "co-sem-061",
  "co-sem-062",
  "co-sem-063",
  "co-sem-064",
  "co-sem-065",
  "co-sem-066",
  "co-sem-067",
  "co-sem-068",
  "co-sem-069",
  "co-sem-070",
  "co-sem-071",
  "co-sem-072",
  "co-sem-073",
  "co-sem-074",
  "co-sem-075",
  "co-sem-076",
  "co-sem-077",
  "co-sem-078",
  "co-sem-079",
  "co-sem-080",
  "co-sem-081",
  "co-sem-086",
  "co-sem-087",
  "co-sem-088",
  "co-sem-089",
  "co-sem-090",
  "co-sem-091",
  "co-sem-092",
  "co-sem-093",
  "co-sem-094",
  "co-sem-095",
  "co-sem-097",
  "co-sem-100",
  "co-sem-101",
  "co-sem-102",
  "co-sem-103",
  "co-sem-104",
  "co-sem-107",
  "co-sem-108",
  "co-sem-109",
  "co-sem-110",
  "co-sem-111",
  "co-sem-112",
  "co-sem-113",
  "co-sem-114",
  "co-sem-116",
  "co-sem-117",
  "co-sem-118",
  "co-sem-119",
  "co-sem-120",
  "co-sem-121",
  "co-sem-122",
  "co-sem-123",
  "co-sem-124",
  "co-sem-125",
  "co-sem-126",
  "co-sem-127",
  "co-sem-128",
  "co-sem-129",
  "co-sem-130",
  "co-sem-131",
  "co-sem-132",
  "co-sem-134",
  "co-sem-135",
  "co-sem-136",
  "co-sem-137",
  "co-sem-138",
  "co-sem-139",
  "co-sem-141",
  "co-sem-142",
]

EXPLICIT_CONFIGURATION_IDS = {
  "checkout-pilot-001",
  "checkout-co-sem-027",
}

EXPLICIT_SEED_IDS = {
  "co-sem-001",
  "co-sem-002",
  "co-sem-027",
}


def _manifest() -> dict:
  return json.loads(REGISTRY.read_text(encoding="utf-8"))


def _normal_configuration(
  variant_id: str,
  *,
  app: str = "checkout-flow",
  profile: str | None = None,
) -> dict:
  return {
    "desired_activation": "benchmark_runner_profile",
    "current_activation_status": "focused_runner_runtime_profile_injection_supported",
    "description": f"Single-case profile for implemented dataset case {variant_id}.",
    "configuration_id": profile if profile is not None else f"checkout-{variant_id}",
    "baseline_configuration": "clean",
    "individual_seed_activation_role": "debugging_and_focused_validation",
    "seed_ids": [
      variant_id,
    ],
    "intended_use": "implemented_dataset_case_not_accepted",
    "preserves_workflow_routes": True,
    "app": app,
    "status": "implemented",
    "planned_seed_count": 1,
  }


def _expected_configuration_ids() -> list[str]:
  ids: list[str] = []
  emitted_explicit: set[str] = set()
  explicit_by_seed = {
    "co-sem-001": "checkout-pilot-001",
    "co-sem-002": "checkout-pilot-001",
    "co-sem-027": "checkout-co-sem-027",
  }
  for variant_id in EXPECTED_VARIANT_IDS:
    explicit_id = explicit_by_seed.get(variant_id)
    if explicit_id is not None:
      if explicit_id not in emitted_explicit:
        ids.append(explicit_id)
        emitted_explicit.add(explicit_id)
      continue
    app_prefix = "booking" if variant_id.startswith("bs-") else "checkout"
    ids.append(f"{app_prefix}-{variant_id}")
  return ids


def test_registry_loader_returns_compatibility_shape():
  registry = load_benchmark_registry(REGISTRY)

  assert list(registry) == [
    "variants",
    "description",
    "schema_version",
    "benchmark_generation",
    "seeded_configurations",
    "notes",
  ]
  assert registry["schema_version"] == "benchmark-case-registry-v1"
  assert registry["benchmark_generation"] == "controlled-local-spas"
  assert len(registry["variants"]) == 163
  assert len(registry["seeded_configurations"]) == 162


def test_registry_manifest_stores_only_explicit_configuration_exceptions():
  manifest = _manifest()
  explicit_configurations = manifest["explicit_seeded_configurations"]

  assert "seeded_configurations" not in manifest
  assert len(explicit_configurations) == 2
  assert [
    configuration["configuration_id"]
    for configuration in explicit_configurations
  ] == ["checkout-pilot-001", "checkout-co-sem-027"]


def test_registry_loader_preserves_variant_order_and_deterministic_configuration_order():
  registry = load_benchmark_registry(REGISTRY)

  assert [variant["variant_id"] for variant in registry["variants"]] == EXPECTED_VARIANT_IDS
  configuration_ids = [
    configuration["configuration_id"]
    for configuration in registry["seeded_configurations"]
  ]
  assert configuration_ids == _expected_configuration_ids()
  assert len(configuration_ids) == len(set(configuration_ids))
  assert configuration_ids[0] == "booking-bs-sem-112"
  assert configuration_ids[-1] == "checkout-co-sem-142"


def test_registry_loader_preserves_explicit_configuration_exceptions():
  manifest = _manifest()
  registry = load_benchmark_registry(REGISTRY)
  explicit_configurations = {
    configuration["configuration_id"]: configuration
    for configuration in manifest["explicit_seeded_configurations"]
  }
  assembled_configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }

  assert assembled_configurations["checkout-pilot-001"] == explicit_configurations["checkout-pilot-001"]
  assert assembled_configurations["checkout-pilot-001"]["seed_ids"] == ["co-sem-001", "co-sem-002"]
  assert assembled_configurations["checkout-pilot-001"]["planned_seed_count"] == 2
  assert assembled_configurations["checkout-co-sem-027"] == explicit_configurations["checkout-co-sem-027"]
  assert assembled_configurations["checkout-co-sem-027"]["seed_ids"] == ["co-sem-027"]
  assert assembled_configurations["checkout-co-sem-027"]["acquisition_requirements"] == [
    "controlled_support_destination_capture"
  ]


def test_registry_loader_synthesizes_only_ordinary_single_case_configurations():
  registry = load_benchmark_registry(REGISTRY)
  configurations = registry["seeded_configurations"]
  normal_configurations = [
    configuration
    for configuration in configurations
    if configuration["configuration_id"] not in EXPLICIT_CONFIGURATION_IDS
  ]

  assert len(normal_configurations) == 160
  for configuration in normal_configurations:
    seed_ids = configuration["seed_ids"]
    assert len(seed_ids) == 1
    assert seed_ids[0] not in EXPLICIT_SEED_IDS
    if seed_ids[0].startswith("bs-"):
      assert configuration == _normal_configuration(
        seed_ids[0],
        app="booking-scheduler",
        profile=f"booking-{seed_ids[0]}",
      )
    else:
      assert configuration == _normal_configuration(seed_ids[0])


def test_registry_loader_derives_normal_configuration_from_variant_metadata(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_dir = tmp_path / "families"
  family_dir.mkdir()
  variant = {
    "variant_id": "bs-sem-999",
    "candidate_type": "button-label-mismatch",
    "app": "booking-scheduler",
    "profile": "booking-bs-sem-999",
    "baseline_behavior": "The booking action has a descriptive label.",
    "seeded_behavior": "The booking action has a mismatched label.",
    "expected_evidence": {
      "bucket": "buttons",
      "selector_hint": "[data-testid=\"booking-action\"]",
    },
  }
  manifest.write_text(
    json.dumps(
      {
        "family_files": ["families/button-label-mismatch.json"],
        "explicit_seeded_configurations": [],
      }
    ),
    encoding="utf-8",
  )
  (family_dir / "button-label-mismatch.json").write_text(
    json.dumps(
      {
        "candidate_type": "button-label-mismatch",
        "variants": [variant],
      }
    ),
    encoding="utf-8",
  )

  registry = load_benchmark_registry(manifest)

  assert registry["variants"] == [variant]
  assert registry["variants"][0]["expected_evidence"] == variant["expected_evidence"]
  assert registry["seeded_configurations"] == [
    _normal_configuration(
      "bs-sem-999",
      app="booking-scheduler",
      profile="booking-bs-sem-999",
    )
  ]
  assert "Checkout" not in registry["seeded_configurations"][0]["description"]


def test_registry_loader_does_not_synthesize_explicitly_owned_seeds():
  registry = load_benchmark_registry(REGISTRY)
  configuration_ids = [
    configuration["configuration_id"]
    for configuration in registry["seeded_configurations"]
  ]

  assert "checkout-co-sem-001" not in configuration_ids
  assert "checkout-co-sem-002" not in configuration_ids
  assert configuration_ids.count("checkout-co-sem-027") == 1
  assert configuration_ids.count("checkout-pilot-001") == 1


def test_registry_loader_representative_normal_config_matches_legacy_shape():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }

  assert configurations["checkout-co-sem-081"] == _normal_configuration("co-sem-081")
  assert configurations["checkout-co-sem-101"] == _normal_configuration("co-sem-101")
  assert configurations["checkout-co-sem-102"] == _normal_configuration("co-sem-102")
  assert configurations["checkout-co-sem-080"] == _normal_configuration("co-sem-080")
  assert configurations["checkout-co-sem-075"] == _normal_configuration("co-sem-075")
  assert configurations["checkout-co-sem-074"] == _normal_configuration("co-sem-074")
  assert configurations["checkout-co-sem-064"] == _normal_configuration("co-sem-064")
  assert configurations["checkout-co-sem-062"] == _normal_configuration("co-sem-062")
  assert configurations["checkout-co-sem-036"] == _normal_configuration("co-sem-036")


def test_bs_sem_112_uses_booking_profile_and_stable_slot_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-112"] == _normal_configuration(
    "bs-sem-112",
    app="booking-scheduler",
    profile="booking-bs-sem-112",
  )

  variant = variants["bs-sem-112"]
  expected_evidence = variant["expected_evidence"]
  action_context = expected_evidence["candidate_evidence"]["supporting"][
    "button_action_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-112"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.schedule.slot.0900",
      "mutation_property": "accessibleName",
    }
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="slot-button-0900"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "button",
    "type": "button",
    "text": "09:00 Available",
    "accessible_name": "13:00 Available",
    "aria_label": "13:00 Available",
  }
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "slot-button-0900",
  }


def test_bs_sem_113_uses_booking_profile_and_current_date_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-113"] == _normal_configuration(
    "bs-sem-113",
    app="booking-scheduler",
    profile="booking-bs-sem-113",
  )

  variant = variants["bs-sem-113"]
  expected_evidence = variant["expected_evidence"]
  action_context = expected_evidence["candidate_evidence"]["supporting"][
    "button_action_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-113"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.schedule.slot.1400",
      "mutation_property": "accessibleName",
    }
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="slot-button-1400"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "button",
    "type": "button",
    "text": "14:00 Available",
    "accessible_name": "14:00 Available on June 16, 2026",
    "aria_label": "14:00 Available on June 16, 2026",
  }
  assert action_context["local_context"] == {
    "section_heading": "Available times for June 18, 2026",
  }
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "slot-button-1400",
  }


def test_bs_sem_114_uses_booking_profile_and_service_link_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-114"] == _normal_configuration(
    "bs-sem-114",
    app="booking-scheduler",
    profile="booking-bs-sem-114",
  )

  variant = variants["bs-sem-114"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-114"
  assert variant["candidate_type"] == "link-text-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.changeService",
      "mutation_property": "text",
    }
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="change-service"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Change appointment",
    "accessible_name": "Change appointment",
    "href": "/services",
  }
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Change appointment",
    "accessible_name": "Change appointment",
    "href": "/services",
  }
  assert candidate_evidence["supporting"]["context"] == {
    "nearby_text": "NameConsultationDuration30 minutes",
    "section_heading": "Service",
  }
  assert candidate_evidence["supporting"][
    "link_destination_context_v1"
  ] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "/services",
    "resolved_path": "/services",
  }


def test_bs_sem_115_uses_booking_profile_and_observed_destination_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-115"] == _normal_configuration(
    "bs-sem-115",
    app="booking-scheduler",
    profile="booking-bs-sem-115",
  )

  variant = variants["bs-sem-115"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-115"
  assert "bs-sem-115-change-service-schedule-v1" in variant["validation_approach"]
  assert variant["candidate_type"] == "link-text-mismatch"
  assert variant["graph_context_needed"] == "required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.changeService",
      "mutation_property": "activationTargetRoute",
    }
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="change-service"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Change service",
    "accessible_name": "Change service",
    "href": "/services",
  }
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Change service",
    "accessible_name": "Change service",
    "href": "/services",
  }
  supporting = candidate_evidence["supporting"]
  assert supporting["context"] == {"section_heading": "Service"}
  assert supporting["link_destination_context_v1"] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "/services",
    "resolved_path": "/services",
  }
  assert supporting["destination_state_context_v1"] == {
    "schema_version": "destination_state_context_v1",
    "match_count": 1,
    "destinations": [
      {
        "target_route": "/schedule",
        "target_title": "Schedule appointment | Booking Scheduler Benchmark",
        "target_primary_headings": [
          {
            "level": 1,
            "tag": "h1",
            "text": "Schedule appointment",
            "accessible_name": "Schedule appointment",
          }
        ],
      }
    ],
  }


def test_bs_sem_120_uses_cancellation_identity_and_rescheduling_fragment():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-120"] == _normal_configuration(
    "bs-sem-120",
    app="booking-scheduler",
    profile="booking-bs-sem-120",
  )

  variant = variants["bs-sem-120"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-120"
  assert variant["candidate_type"] == "link-text-mismatch"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.cancellationLink",
      "mutation_property": "href",
    }
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="cancellation-policy-link"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Cancellation policy",
    "accessible_name": "Cancellation policy",
    "href": "/help#rescheduling",
  }
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Cancellation policy",
    "accessible_name": "Cancellation policy",
    "href": "/help#rescheduling",
  }
  supporting = candidate_evidence["supporting"]
  assert supporting["context"] == {"section_heading": "Clinic and location"}
  assert supporting["structure"]["nearest_heading"] == {
    "selector": "h3#review-provider-heading",
    "tag": "h3",
    "text": "Clinic and location",
  }
  assert supporting["link_destination_context_v1"] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "/help#rescheduling",
    "resolved_path": "/help",
    "fragment": "rescheduling",
  }


def test_bs_sem_120_matcher_rejects_destination_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-120"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "link-text-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["link"]["selector"] = (
    '[data-testid="cancellation-policy-link"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["link"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["link"]["href"] = "/help#cancellation"
  clean_destination = clean["evidence"]["supporting"][
    "link_destination_context_v1"
  ]
  clean_destination["raw_href"] = "/help#cancellation"
  clean_destination["fragment"] = "cancellation"
  assert not matches(clean)

  legitimate_rescheduling_link = deepcopy(seeded)
  sibling = legitimate_rescheduling_link["evidence"]["primary"]["link"]
  sibling.update(
    {
      "selector": '[data-testid="rescheduling-help-link"]',
      "text": "Rescheduling help",
      "accessible_name": "Rescheduling help",
    }
  )
  assert not matches(legitimate_rescheduling_link)

  missing_fragment = deepcopy(seeded)
  del missing_fragment["evidence"]["supporting"][
    "link_destination_context_v1"
  ]["fragment"]
  assert not matches(missing_fragment)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["context"]["section_heading"] = (
    "Date and time"
  )
  assert not matches(wrong_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/confirmation"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_121_uses_change_service_identity_and_accessible_name():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-121"] == _normal_configuration(
    "bs-sem-121",
    app="booking-scheduler",
    profile="booking-bs-sem-121",
  )

  variant = variants["bs-sem-121"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-121"
  assert variant["candidate_type"] == "link-text-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.changeService",
      "mutation_property": "accessibleName",
    }
  ]
  assert expected_evidence["selector_hint"] == '[data-testid="change-service"]'
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Change service",
    "accessible_name": "Change service and cancel booking",
    "href": "/services",
  }
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Change service",
    "accessible_name": "Change service and cancel booking",
    "href": "/services",
  }
  assert candidate_evidence["supporting"]["context"] == {
    "nearby_text": "NameConsultationDuration30 minutes",
    "section_heading": "Service",
  }
  assert candidate_evidence["supporting"]["structure"]["nearest_heading"] == {
    "selector": "h3#review-service-heading",
    "tag": "h3",
    "text": "Service",
  }
  assert candidate_evidence["supporting"][
    "link_destination_context_v1"
  ] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "/services",
    "resolved_path": "/services",
  }


def test_bs_sem_121_matcher_rejects_identity_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-121"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "link-text-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["link"]["selector"] = (
    '[data-testid="change-service"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["link"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["link"]["accessible_name"] = "Change service"
  assert not matches(clean)

  wrong_visible_text = deepcopy(seeded)
  wrong_visible_text["evidence"]["primary"]["link"]["text"] = "Cancel booking"
  assert not matches(wrong_visible_text)

  wrong_destination = deepcopy(seeded)
  wrong_destination["evidence"]["primary"]["link"]["href"] = "/help#cancellation"
  destination_context = wrong_destination["evidence"]["supporting"][
    "link_destination_context_v1"
  ]
  destination_context["raw_href"] = "/help#cancellation"
  destination_context["resolved_path"] = "/help"
  assert not matches(wrong_destination)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["context"]["section_heading"] = (
    "Date and time"
  )
  assert not matches(wrong_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/confirmation"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_122_uses_directions_identity_and_fragment_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-122"] == _normal_configuration(
    "bs-sem-122",
    app="booking-scheduler",
    profile="booking-bs-sem-122",
  )

  variant = variants["bs-sem-122"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-122"
  assert variant["candidate_type"] == "link-text-mismatch"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.confirmation.directionsLink",
      "mutation_property": "text",
    }
  ]
  assert expected_evidence["selector_hint"] == '[data-testid="directions-link"]'
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Contact clinic",
    "accessible_name": "Contact clinic",
    "href": "/help#directions",
  }
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Contact clinic",
    "accessible_name": "Contact clinic",
    "href": "/help#directions",
  }
  assert candidate_evidence["supporting"]["context"] == {
    "section_heading": "Clinic and location",
  }
  assert candidate_evidence["supporting"]["structure"]["nearest_heading"] == {
    "selector": "h3#confirmation-provider-heading",
    "tag": "h3",
    "text": "Clinic and location",
  }
  assert candidate_evidence["supporting"][
    "link_destination_context_v1"
  ] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "/help#directions",
    "resolved_path": "/help",
    "fragment": "directions",
  }


def test_bs_sem_122_matcher_rejects_sibling_and_route_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-122"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "link-text-mismatch",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4174/confirmation",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["link"]["selector"] = (
    '[data-testid="directions-link"]'
  )

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["link"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["link"]["text"] = "Directions"
  clean["evidence"]["primary"]["link"]["accessible_name"] = "Directions"
  assert not matches(clean)

  genuine_contact = deepcopy(seeded)
  contact_link = genuine_contact["evidence"]["primary"]["link"]
  contact_link["selector"] = '[data-testid="contact-clinic-link"]'
  contact_link["href"] = "/help#contact"
  contact_context = genuine_contact["evidence"]["supporting"][
    "link_destination_context_v1"
  ]
  contact_context["raw_href"] = "/help#contact"
  contact_context["fragment"] = "contact"
  assert not matches(genuine_contact)

  missing_fragment = deepcopy(seeded)
  del missing_fragment["evidence"]["supporting"][
    "link_destination_context_v1"
  ]["fragment"]
  assert not matches(missing_fragment)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["context"]["section_heading"] = (
    "Contact details"
  )
  assert not matches(wrong_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/review"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/review"
  assert not matches(wrong_route)


def test_bs_sem_123_uses_details_submit_and_unconfirmed_review_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-123"
  )

  assert configurations["booking-bs-sem-123"] == _normal_configuration(
    "bs-sem-123",
    app="booking-scheduler",
    profile="booking-bs-sem-123",
  )
  assert variant["profile"] == "booking-bs-sem-123"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.details.continueButton",
      "mutation_property": "accessibleName",
    }
  ]

  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  misleading_name = (
    "Continue to review; this action also confirms the booking now"
  )

  assert expected_candidate["visible_text"] == "Continue to review"
  assert expected_candidate["accessible_name"] == misleading_name
  assert expected_candidate["aria_label"] == misleading_name
  assert expected_candidate["destination_route"] == "/review"
  assert expected_candidate["destination_heading"] == "Review appointment"
  assert expected_candidate["destination_elements"] == [
    {"bucket": "visual_cues", "text": "Confirmation Not available"},
    {
      "bucket": "buttons",
      "text": "Confirm booking",
      "accessible_name": "Confirm booking",
    },
  ]
  assert expected_evidence["selector_hint"] == '[data-testid="details-submit"]'
  assert expected_evidence["attributes"] == {
    "tag": "button",
    "type": "submit",
    "text": "Continue to review",
    "accessible_name": misleading_name,
    "aria_label": misleading_name,
  }
  assert candidate_evidence["primary"]["button"] == {
    "tag": "button",
    "type": "submit",
    "text": "Continue to review",
    "accessible_name": misleading_name,
    "aria_label": misleading_name,
    "disabled": False,
  }
  action_context = candidate_evidence["supporting"][
    "button_action_context_v1"
  ]
  assert action_context["local_context"]["section_heading"] == (
    "Customer details"
  )
  assert action_context["action_evidence"] == {
    "button_type": "submit",
    "data_testid": "details-submit",
  }
  destination = candidate_evidence["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  assert destination["target_route"] == "/review"
  assert destination["target_title"] == (
    "Review appointment | Booking Scheduler Benchmark"
  )
  assert destination["target_primary_headings"] == [
    {
      "level": 1,
      "tag": "h1",
      "text": "Review appointment",
      "accessible_name": "Review appointment",
    }
  ]
  assert destination["target_elements"] == [
    {"bucket": "visual_cues", "text": "Confirmation Not available"},
    {
      "bucket": "buttons",
      "text": "Confirm booking",
      "accessible_name": "Confirm booking",
    },
  ]


def test_bs_sem_123_matcher_rejects_source_and_destination_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-123"
  )
  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "button-label-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4174/details",
      "benchmark_state_id": "BS-S003",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["button"]["selector"] = (
    '[data-testid="details-submit"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["button"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(candidate, expected_candidate),
        route_matches,
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean_button = clean["evidence"]["primary"]["button"]
  clean_button["accessible_name"] = "Continue to review"
  clean_button["aria_label"] = None
  clean_labeling = clean["evidence"]["supporting"][
    "button_action_context_v1"
  ]["labeling"]
  clean_labeling["computed_accessible_name"] = "Continue to review"
  clean_labeling["aria_label"] = None
  assert not matches(clean)

  source_only = deepcopy(seeded)
  del source_only["evidence"]["supporting"]["destination_state_context_v1"]
  assert not matches(source_only)

  confirmed_destination = deepcopy(seeded)
  destination = confirmed_destination["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  destination["target_elements"][0]["text"] = "Confirmation Completed"
  assert not matches(confirmed_destination)

  wrong_destination_route = deepcopy(seeded)
  wrong_destination_route["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]["target_route"] = "/confirmation"
  assert not matches(wrong_destination_route)

  wrong_source = deepcopy(seeded)
  wrong_source["evidence"]["supporting"]["button_action_context_v1"][
    "action_evidence"
  ]["data_testid"] = "confirm-booking"
  assert not matches(wrong_source)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/review"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/review"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_124_uses_confirm_button_and_wrong_details_destination():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-124"
  )

  assert configurations["booking-bs-sem-124"] == _normal_configuration(
    "bs-sem-124",
    app="booking-scheduler",
    profile="booking-bs-sem-124",
  )
  assert variant["profile"] == "booking-bs-sem-124"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.confirmButton",
      "mutation_property": "activationTargetRoute",
    }
  ]

  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert expected_candidate["visible_text"] == "Confirm booking"
  assert expected_candidate["accessible_name"] == "Confirm booking"
  assert expected_candidate["destination_route"] == "/details"
  assert expected_candidate["destination_heading"] == "Booking details"
  assert expected_candidate["destination_elements"] == [
    {"bucket": "visual_cues", "text": "Confirmation Not available"},
    {
      "bucket": "buttons",
      "text": "Continue to review",
      "accessible_name": "Continue to review",
    },
  ]
  assert expected_evidence["selector_hint"] == '[data-testid="confirm-booking"]'
  assert candidate_evidence["primary"]["button"] == {
    "tag": "button",
    "type": "button",
    "text": "Confirm booking",
    "accessible_name": "Confirm booking",
    "disabled": False,
  }
  action_context = candidate_evidence["supporting"][
    "button_action_context_v1"
  ]
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "confirm-booking",
  }
  destination = candidate_evidence["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  assert destination["target_route"] == "/details"
  assert destination["target_title"] == (
    "Booking details | Booking Scheduler Benchmark"
  )
  assert destination["target_primary_headings"][0]["text"] == (
    "Booking details"
  )


def test_bs_sem_124_matcher_rejects_source_and_destination_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-124"
  )
  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "button-label-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
      "benchmark_state_id": "BS-S004",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["button"]["selector"] = (
    '[data-testid="confirm-booking"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["button"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(candidate, expected_candidate),
        route_matches,
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean_destination = deepcopy(seeded)
  destination = clean_destination["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  destination["target_route"] = "/confirmation"
  destination["target_title"] = (
    "Booking confirmed | Booking Scheduler Benchmark"
  )
  destination["target_primary_headings"][0]["text"] = "Booking confirmed"
  assert not matches(clean_destination)

  source_only = deepcopy(seeded)
  del source_only["evidence"]["supporting"]["destination_state_context_v1"]
  assert not matches(source_only)

  confirmed_details = deepcopy(seeded)
  confirmed_details["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]["target_elements"][0]["text"] = (
    "Confirmation Completed"
  )
  assert not matches(confirmed_details)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["supporting"]["button_action_context_v1"][
    "action_evidence"
  ]["data_testid"] = "details-submit"
  assert not matches(wrong_target)

  wrong_label = deepcopy(seeded)
  wrong_label["evidence"]["primary"]["button"]["text"] = "Edit details"
  assert not matches(wrong_label)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_125_uses_completion_button_and_empty_services_destination():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-125"
  )

  assert configurations["booking-bs-sem-125"] == _normal_configuration(
    "bs-sem-125",
    app="booking-scheduler",
    profile="booking-bs-sem-125",
  )
  assert variant["profile"] == "booking-bs-sem-125"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.confirmation.bookAnother",
      "mutation_property": "text",
    }
  ]

  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert expected_candidate["visible_text"] == "View appointment"
  assert expected_candidate["accessible_name"] == "View appointment"
  assert expected_candidate["destination_route"] == "/services"
  assert expected_candidate["destination_heading"] == "Select service"
  assert expected_candidate["destination_elements"] == [
    {"bucket": "visual_cues", "text": "Service Current step"},
    {"bucket": "visual_cues", "text": "Confirmation Not available"},
    {
      "bucket": "landmarks",
      "text": (
        "Booking summary Service No service selected Duration Not selected "
        "Date No date selected Time No time selected"
      ),
      "accessible_name": "Booking summary",
    },
  ]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="book-another-appointment"]'
  )
  assert candidate_evidence["primary"]["button"] == {
    "tag": "button",
    "type": "button",
    "text": "View appointment",
    "accessible_name": "View appointment",
    "disabled": False,
  }
  action_context = candidate_evidence["supporting"][
    "button_action_context_v1"
  ]
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "book-another-appointment",
  }
  assert action_context["local_context"]["nearest_landmark"] == {
    "tag": "section",
    "accessible_name": "Your appointment is confirmed",
  }
  destination = candidate_evidence["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  assert destination["target_route"] == "/services"
  assert destination["target_title"] == (
    "Select service | Booking Scheduler Benchmark"
  )
  assert destination["target_primary_headings"][0]["text"] == (
    "Select service"
  )


def test_bs_sem_125_matcher_rejects_label_and_reset_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-125"
  )
  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "button-label-mismatch",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4174/confirmation",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["button"]["selector"] = (
    '[data-testid="book-another-appointment"]'
  )

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["button"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(candidate, expected_candidate),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean_label = deepcopy(seeded)
  clean_button = clean_label["evidence"]["primary"]["button"]
  clean_button["text"] = "Book another appointment"
  clean_button["accessible_name"] = "Book another appointment"
  assert not matches(clean_label)

  wrong_destination = deepcopy(seeded)
  destination = wrong_destination["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]
  destination["target_route"] = "/confirmation"
  destination["target_title"] = (
    "Booking confirmed | Booking Scheduler Benchmark"
  )
  destination["target_primary_headings"][0]["text"] = "Booking confirmed"
  assert not matches(wrong_destination)

  source_only = deepcopy(seeded)
  del source_only["evidence"]["supporting"]["destination_state_context_v1"]
  assert not matches(source_only)

  retained_booking = deepcopy(seeded)
  retained_booking["evidence"]["supporting"][
    "destination_state_context_v1"
  ]["destinations"][0]["target_elements"][2]["text"] = (
    "Booking summary Service Consultation Duration 30 minutes "
    "Date June 16, 2026 Time 09:00"
  )
  assert not matches(retained_booking)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["supporting"]["button_action_context_v1"][
    "action_evidence"
  ]["data_testid"] = "confirm-booking"
  assert not matches(wrong_target)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["button_action_context_v1"][
    "local_context"
  ]["nearest_landmark"]["accessible_name"] = "Choose a service"
  assert not matches(wrong_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/services"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/services"
  assert not matches(wrong_route)


def test_bs_sem_126_uses_services_continue_button_and_state_local_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-126"
  )

  assert configurations["booking-bs-sem-126"] == _normal_configuration(
    "bs-sem-126",
    app="booking-scheduler",
    profile="booking-bs-sem-126",
  )
  assert variant["profile"] == "booking-bs-sem-126"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S001"],
    "routes": ["/services"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.services.continueButton",
      "mutation_property": "text",
    }
  ]

  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert expected_candidate["visible_text"] == "Continue to details"
  assert expected_candidate["accessible_name"] == "Continue to details"
  assert "destination_route" not in expected_candidate
  assert expected_evidence["selector_hint"] == (
    '[data-testid="continue-to-schedule"]'
  )
  assert candidate_evidence["primary"]["button"] == {
    "tag": "button",
    "type": "button",
    "text": "Continue to details",
    "accessible_name": "Continue to details",
    "disabled": False,
  }
  action_context = candidate_evidence["supporting"][
    "button_action_context_v1"
  ]
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "continue-to-schedule",
  }
  assert action_context["local_context"]["nearest_landmark"] == {
    "tag": "section",
    "accessible_name": "Choose a service",
  }
  assert action_context["local_context"]["section_heading"] == (
    "Booking progress"
  )
  assert action_context["local_context"]["parent_text"] == (
    "Booking progressServiceCurrent stepScheduleAvailableDetailsNot availableReviewNot availableConfirmationNot availableChoose a serviceSelect one deterministic fixture service before scheduling.Appointment locationClinicHarbor Point ClinicLocation24 Cedar Lane, NorthbridgePreparation informationAvailable servicesConsultation30 minutesInitial planning appointment for the benchmark fixture.Repair assessment45 minutesAssessment appointment with a longer fixed duration.Follow-up call15 minutesShort fol"
  )


def test_bs_sem_126_matcher_rejects_label_state_and_identity_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-126"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "button-label-mismatch",
    "state_context": {
      "route": "/services",
      "url": "http://127.0.0.1:4174/services",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["button"]["selector"] = (
    '[data-testid="continue-to-schedule"]'
  )

  def matches(
    candidate: dict,
    *,
    canonical_state_matches: bool = True,
  ) -> bool:
    primary = candidate["evidence"]["primary"]["button"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean_label = deepcopy(seeded)
  clean_button = clean_label["evidence"]["primary"]["button"]
  clean_button["text"] = "Continue to schedule"
  clean_button["accessible_name"] = "Continue to schedule"
  assert not matches(clean_label)

  no_selection = deepcopy(seeded)
  no_selection["evidence"]["primary"]["button"]["disabled"] = True
  assert not matches(no_selection)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["supporting"]["button_action_context_v1"][
    "action_evidence"
  ]["data_testid"] = "continue-to-details"
  assert not matches(wrong_target)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["button_action_context_v1"][
    "local_context"
  ]["nearest_landmark"]["accessible_name"] = "Enter your details"
  assert not matches(wrong_context)

  wrong_progress = deepcopy(seeded)
  wrong_progress["evidence"]["supporting"]["button_action_context_v1"][
    "local_context"
  ]["section_heading"] = "Customer details"
  assert not matches(wrong_progress)

  missing_ordered_progress = deepcopy(seeded)
  del missing_ordered_progress["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]["parent_text"]
  assert not matches(missing_ordered_progress)

  schedule_unavailable = deepcopy(seeded)
  schedule_context = schedule_unavailable["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  schedule_context["parent_text"] = schedule_context["parent_text"].replace(
    "ScheduleAvailable",
    "ScheduleNot available",
  )
  assert not matches(schedule_unavailable)

  details_available = deepcopy(seeded)
  details_context = details_available["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  details_context["parent_text"] = details_context["parent_text"].replace(
    "DetailsNot available",
    "DetailsAvailable",
  )
  assert not matches(details_available)

  contradictory_progress = deepcopy(seeded)
  contradictory_context = contradictory_progress["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  contradictory_context["parent_text"] = contradictory_context[
    "parent_text"
  ].replace(
    "ServiceCurrent stepScheduleAvailableDetailsNot available",
    "ServiceCompletedScheduleNot availableDetailsCurrent step",
  )
  assert not matches(contradictory_progress)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_127_uses_schedule_continue_button_and_state_local_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-127"
  )

  assert configurations["booking-bs-sem-127"] == _normal_configuration(
    "bs-sem-127",
    app="booking-scheduler",
    profile="booking-bs-sem-127",
  )
  assert variant["profile"] == "booking-bs-sem-127"
  assert variant["candidate_type"] == "button-label-mismatch"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.schedule.continueButton",
      "mutation_property": "text",
    }
  ]

  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert expected_candidate["visible_text"] == "Confirm booking"
  assert expected_candidate["accessible_name"] == "Confirm booking"
  assert "destination_route" not in expected_candidate
  assert expected_evidence["selector_hint"] == (
    '[data-testid="continue-to-details"]'
  )
  assert candidate_evidence["primary"]["button"] == {
    "tag": "button",
    "type": "button",
    "text": "Confirm booking",
    "accessible_name": "Confirm booking",
    "disabled": False,
  }
  action_context = candidate_evidence["supporting"][
    "button_action_context_v1"
  ]
  assert action_context["action_evidence"] == {
    "button_type": "button",
    "data_testid": "continue-to-details",
  }
  assert action_context["local_context"]["nearest_landmark"] == {
    "tag": "section",
    "accessible_name": "Choose a date and time",
  }
  assert action_context["local_context"]["section_heading"] == (
    "Booking progress"
  )
  parent_text = action_context["local_context"]["parent_text"]
  assert "ScheduleCurrent step" in parent_text
  assert "DetailsAvailable" in parent_text
  assert "ReviewNot available" in parent_text
  assert "ConfirmationNot available" in parent_text
  assert "Available times for June 16, 2026" in parent_text
  assert "09:00Selected" in parent_text


def test_bs_sem_127_matcher_rejects_label_state_and_identity_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-127"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "button-label-mismatch",
    "state_context": {
      "route": "/schedule",
      "url": "http://127.0.0.1:4174/schedule",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["button"]["selector"] = (
    '[data-testid="continue-to-details"]'
  )

  def matches(
    candidate: dict,
    *,
    canonical_state_matches: bool = True,
  ) -> bool:
    primary = candidate["evidence"]["primary"]["button"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean_label = deepcopy(seeded)
  clean_button = clean_label["evidence"]["primary"]["button"]
  clean_button["text"] = "Continue to details"
  clean_button["accessible_name"] = "Continue to details"
  assert not matches(clean_label)

  missing_appointment = deepcopy(seeded)
  missing_context = missing_appointment["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  missing_context["parent_text"] = missing_context["parent_text"].replace(
    "Available times for June 16, 2026",
    "Choose a supported fixture date",
  )
  assert not matches(missing_appointment)

  wrong_slot = deepcopy(seeded)
  wrong_slot_context = wrong_slot["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  wrong_slot_context["parent_text"] = wrong_slot_context[
    "parent_text"
  ].replace("09:00Selected", "13:00Selected")
  assert not matches(wrong_slot)

  details_current = deepcopy(seeded)
  details_context = details_current["evidence"]["supporting"][
    "button_action_context_v1"
  ]["local_context"]
  details_context["parent_text"] = details_context["parent_text"].replace(
    "ScheduleCurrent stepDetailsAvailable",
    "ScheduleCompletedDetailsCurrent step",
  )
  assert not matches(details_current)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["supporting"]["button_action_context_v1"][
    "action_evidence"
  ]["data_testid"] = "confirm-booking"
  assert not matches(wrong_target)

  wrong_context = deepcopy(seeded)
  wrong_context["evidence"]["supporting"]["button_action_context_v1"][
    "local_context"
  ]["nearest_landmark"]["accessible_name"] = "Review appointment details"
  assert not matches(wrong_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_116_uses_booking_profile_and_structured_service_label_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-116"] == _normal_configuration(
    "bs-sem-116",
    app="booking-scheduler",
    profile="booking-bs-sem-116",
  )

  variant = variants["bs-sem-116"]
  expected_evidence = variant["expected_evidence"]
  label_context = expected_evidence["candidate_evidence"]["supporting"][
    "form_label_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-116"
  assert variant["candidate_type"] == "form-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S001"],
    "routes": ["/services"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.services.consultation",
      "mutation_property": "serviceName",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "service-svc-consultation",
    "name": "service",
  }
  assert label_context["labeling"]["label_sources"][0]["text_segments"] == [
    "Repair assessment",
    "30 minutes",
    "Initial planning appointment for the benchmark fixture.",
  ]


def test_bs_sem_128_uses_date_identity_and_native_time_label_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-128"] == _normal_configuration(
    "bs-sem-128",
    app="booking-scheduler",
    profile="booking-bs-sem-128",
  )

  variant = variants["bs-sem-128"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  form_label_context = candidate_evidence["supporting"][
    "form_label_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-128"
  assert variant["candidate_type"] == "form-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "labelText",
      "subject": "booking.schedule.date",
    }
  ]
  assert expected_evidence["control"] == {"id": "booking-date"}
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "date",
    "required": False,
    "aria_describedby": "booking-date-help",
    "accessible_name": "Appointment time",
    "label": "Appointment time",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#booking-date",
    "tag": "input",
    "type": "date",
    "id": "booking-date",
    "required": False,
    "aria_describedby": "booking-date-help",
    "accessible_name": "Appointment time",
    "label": "Appointment time",
  }
  assert form_label_context["labeling"] == {
    "visible_label": "Appointment time",
    "computed_accessible_name": "Appointment time",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Appointment time"],
      }
    ],
    "visible_label_in_accessible_name": True,
  }
  assert form_label_context["field_purpose_evidence"] == {
    "type": "date",
    "id": "booking-date",
    "descriptions": [
      {
        "selector": "p#booking-date-help",
        "text": (
          "Supported fixture dates: June 16, 2026 and June 18, 2026."
        ),
        "relationship_type": "describes",
        "method": "aria-describedby",
      }
    ],
    "form_step_or_route_context": {"route": "/schedule"},
  }
  assert candidate_evidence["supporting"]["structure"] == {
    "nearest_heading": {
      "selector": "h2#schedule-heading",
      "text": "Choose a date and time",
    }
  }


def test_bs_sem_129_uses_phone_identity_and_native_email_label_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-129"] == _normal_configuration(
    "bs-sem-129",
    app="booking-scheduler",
    profile="booking-bs-sem-129",
  )

  variant = variants["bs-sem-129"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  form_label_context = candidate_evidence["supporting"][
    "form_label_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-129"
  assert variant["candidate_type"] == "form-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "labelText",
      "subject": "booking.details.phone",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-phone",
    "name": "phone",
  }
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "tel",
    "autocomplete": "tel",
    "required": True,
    "accessible_name": "EmailRequired",
    "label": "EmailRequired",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#details-phone",
    "tag": "input",
    "type": "tel",
    "name": "phone",
    "id": "details-phone",
    "autocomplete": "tel",
    "required": True,
    "accessible_name": "EmailRequired",
    "label": "EmailRequired",
  }
  assert form_label_context["labeling"] == {
    "visible_label": "Email REQUIRED",
    "computed_accessible_name": "EmailRequired",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Email", "Required"],
      }
    ],
    "visible_label_in_accessible_name": True,
  }
  assert form_label_context["field_purpose_evidence"] == {
    "type": "tel",
    "name": "phone",
    "id": "details-phone",
    "autocomplete": "tel",
    "form_step_or_route_context": {"route": "/details"},
  }


def test_bs_sem_151_uses_contact_email_identity_and_username_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-151"] == _normal_configuration(
    "bs-sem-151",
    app="booking-scheduler",
    profile="booking-bs-sem-151",
  )

  variant = variants["bs-sem-151"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  autocomplete_context = candidate_evidence["supporting"][
    "autocomplete_purpose_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-151"
  assert variant["candidate_type"] == "autocomplete-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.details.email",
      "mutation_property": "autocomplete",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-email",
    "name": "email",
  }
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "email",
    "autocomplete": "username",
    "required": True,
    "accessible_name": "EmailRequired",
    "label": "EmailRequired",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#details-email",
    "tag": "input",
    "type": "email",
    "name": "email",
    "id": "details-email",
    "autocomplete": "username",
    "required": True,
    "accessible_name": "EmailRequired",
    "label": "EmailRequired",
  }
  assert autocomplete_context["control"] == {
    "selector": "input#details-email",
    "tag": "input",
    "type": "email",
    "name": "email",
    "id": "details-email",
    "autocomplete": "username",
    "required": True,
    "value_state": "empty",
  }
  assert autocomplete_context["labeling"] == {
    "visible_label": "Email REQUIRED",
    "computed_accessible_name": "EmailRequired",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Email", "Required"],
      }
    ],
  }
  assert autocomplete_context["field_purpose_evidence"] == {
    "input_type": "email",
    "name": "email",
    "id": "details-email",
    "visible_label": "Email REQUIRED",
    "computed_accessible_name": "EmailRequired",
    "form_step_or_route_context": {
      "route": "/details",
      "section_heading": "Customer details",
      "title": "Booking details | Booking Scheduler Benchmark",
    },
  }
  assert autocomplete_context["autocomplete_evidence"] == {
    "raw_value": "username",
    "tokens": ["username"],
    "section_tokens": [],
    "context_tokens": [],
    "purpose_token": "username",
    "recognized_purpose": "username",
    "token_category": "authentication",
    "is_known_token": True,
    "unknown_tokens": [],
  }


def test_bs_sem_151_matcher_rejects_semantic_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-151"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  seeded = {
    "candidate_type": "autocomplete-purpose-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4173/details",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["form_control"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["form_control"]["autocomplete"] = "email"
  clean_context = clean["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  clean_context["control"]["autocomplete"] = "email"
  clean_context["autocomplete_evidence"].update(
    {
      "raw_value": "email",
      "tokens": ["email"],
      "purpose_token": "email",
      "recognized_purpose": "email address",
      "token_category": "email",
    }
  )
  assert not matches(clean)

  wrong_target = deepcopy(seeded)
  wrong_primary = wrong_target["evidence"]["primary"]["form_control"]
  wrong_primary.update(
    {
      "selector": "input#details-phone",
      "type": "tel",
      "name": "phone",
      "id": "details-phone",
      "label": "PhoneRequired",
      "accessible_name": "PhoneRequired",
    }
  )
  wrong_context = wrong_target["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  wrong_context["control"].update(
    {
      "selector": "input#details-phone",
      "type": "tel",
      "name": "phone",
      "id": "details-phone",
    }
  )
  wrong_context["labeling"].update(
    {
      "visible_label": "Phone REQUIRED",
      "computed_accessible_name": "PhoneRequired",
    }
  )
  wrong_context["labeling"]["label_sources"][0]["text_segments"] = [
    "Phone",
    "Required",
  ]
  wrong_context["field_purpose_evidence"].update(
    {
      "input_type": "tel",
      "name": "phone",
      "id": "details-phone",
      "visible_label": "Phone REQUIRED",
      "computed_accessible_name": "PhoneRequired",
    }
  )
  assert not matches(wrong_target)

  missing_identity = deepcopy(seeded)
  del missing_identity["evidence"]["primary"]["form_control"]["id"]
  del missing_identity["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["control"]["id"]
  assert not matches(missing_identity)

  wrong_purpose = deepcopy(seeded)
  wrong_purpose["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]["input_type"] = "tel"
  assert not matches(wrong_purpose)

  authentication_context = deepcopy(seeded)
  authentication_context["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]["form_step_or_route_context"][
    "section_heading"
  ] = "Account sign in"
  assert not matches(authentication_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4173/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_152_uses_phone_identity_and_fax_context_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-152"] == _normal_configuration(
    "bs-sem-152",
    app="booking-scheduler",
    profile="booking-bs-sem-152",
  )

  variant = variants["bs-sem-152"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  autocomplete_context = candidate_evidence["supporting"][
    "autocomplete_purpose_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-152"
  assert variant["candidate_type"] == "autocomplete-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.details.phone",
      "mutation_property": "autocomplete",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-phone",
    "name": "phone",
  }
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "tel",
    "autocomplete": "fax tel",
    "required": True,
    "accessible_name": "PhoneRequired",
    "label": "PhoneRequired",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#details-phone",
    "tag": "input",
    "type": "tel",
    "name": "phone",
    "id": "details-phone",
    "autocomplete": "fax tel",
    "required": True,
    "accessible_name": "PhoneRequired",
    "label": "PhoneRequired",
  }
  assert autocomplete_context["control"] == {
    "selector": "input#details-phone",
    "tag": "input",
    "type": "tel",
    "name": "phone",
    "id": "details-phone",
    "autocomplete": "fax tel",
    "required": True,
    "value_state": "empty",
  }
  assert autocomplete_context["labeling"] == {
    "visible_label": "Phone REQUIRED",
    "computed_accessible_name": "PhoneRequired",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Phone", "Required"],
      }
    ],
  }
  assert autocomplete_context["field_purpose_evidence"] == {
    "input_type": "tel",
    "name": "phone",
    "id": "details-phone",
    "visible_label": "Phone REQUIRED",
    "computed_accessible_name": "PhoneRequired",
    "form_step_or_route_context": {
      "route": "/details",
      "section_heading": "Customer details",
      "title": "Booking details | Booking Scheduler Benchmark",
    },
  }
  assert autocomplete_context["autocomplete_evidence"] == {
    "raw_value": "fax tel",
    "tokens": ["fax", "tel"],
    "section_tokens": [],
    "context_tokens": ["fax"],
    "purpose_token": "tel",
    "recognized_purpose": "telephone number",
    "token_category": "tel",
    "is_known_token": True,
    "unknown_tokens": [],
  }


def test_bs_sem_152_matcher_rejects_semantic_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-152"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  seeded = {
    "candidate_type": "autocomplete-purpose-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4173/details",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["form_control"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["form_control"]["autocomplete"] = "tel"
  clean_context = clean["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  clean_context["control"]["autocomplete"] = "tel"
  clean_context["autocomplete_evidence"].update(
    {
      "raw_value": "tel",
      "tokens": ["tel"],
      "context_tokens": [],
      "purpose_token": "tel",
      "recognized_purpose": "telephone number",
      "token_category": "tel",
    }
  )
  assert not matches(clean)

  missing_fax_context = deepcopy(seeded)
  missing_fax_context["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["autocomplete_evidence"]["context_tokens"] = []
  assert not matches(missing_fax_context)

  legitimate_email = deepcopy(seeded)
  email_primary = legitimate_email["evidence"]["primary"]["form_control"]
  email_primary.update(
    {
      "selector": "input#details-email",
      "type": "email",
      "name": "email",
      "id": "details-email",
      "label": "EmailRequired",
      "accessible_name": "EmailRequired",
    }
  )
  email_context = legitimate_email["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  email_context["control"].update(
    {
      "selector": "input#details-email",
      "type": "email",
      "name": "email",
      "id": "details-email",
    }
  )
  email_context["labeling"].update(
    {
      "visible_label": "Email REQUIRED",
      "computed_accessible_name": "EmailRequired",
    }
  )
  email_context["labeling"]["label_sources"][0]["text_segments"] = [
    "Email",
    "Required",
  ]
  email_context["field_purpose_evidence"].update(
    {
      "input_type": "email",
      "name": "email",
      "id": "details-email",
      "visible_label": "Email REQUIRED",
      "computed_accessible_name": "EmailRequired",
    }
  )
  assert not matches(legitimate_email)

  missing_identity = deepcopy(seeded)
  del missing_identity["evidence"]["primary"]["form_control"]["id"]
  del missing_identity["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["control"]["id"]
  assert not matches(missing_identity)

  wrong_purpose = deepcopy(seeded)
  wrong_purpose["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]["input_type"] = "email"
  assert not matches(wrong_purpose)

  wrong_type_and_name = deepcopy(seeded)
  wrong_type_and_name["evidence"]["primary"]["form_control"].update(
    {"type": "text", "name": "contact"}
  )
  assert not matches(wrong_type_and_name)

  missing_context = deepcopy(seeded)
  del missing_context["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]["form_step_or_route_context"][
    "section_heading"
  ]
  assert not matches(missing_context)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4173/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_153_uses_full_name_identity_and_organization_title_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-153"] == _normal_configuration(
    "bs-sem-153",
    app="booking-scheduler",
    profile="booking-bs-sem-153",
  )

  variant = variants["bs-sem-153"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  autocomplete_context = candidate_evidence["supporting"][
    "autocomplete_purpose_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-153"
  assert variant["candidate_type"] == "autocomplete-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.details.fullName",
      "mutation_property": "autocomplete",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-fullName",
    "name": "fullName",
  }
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "text",
    "autocomplete": "organization-title",
    "required": True,
    "accessible_name": "Full nameRequired",
    "label": "Full nameRequired",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#details-fullName",
    "tag": "input",
    "type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "autocomplete": "organization-title",
    "required": True,
    "accessible_name": "Full nameRequired",
    "label": "Full nameRequired",
  }
  assert autocomplete_context["control"] == {
    "selector": "input#details-fullName",
    "tag": "input",
    "type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "autocomplete": "organization-title",
    "required": True,
    "value_state": "empty",
  }
  assert autocomplete_context["labeling"] == {
    "visible_label": "Full name REQUIRED",
    "computed_accessible_name": "Full nameRequired",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Full name", "Required"],
      }
    ],
  }
  assert autocomplete_context["field_purpose_evidence"] == {
    "input_type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "visible_label": "Full name REQUIRED",
    "computed_accessible_name": "Full nameRequired",
    "form_step_or_route_context": {
      "route": "/details",
      "section_heading": "Customer details",
      "title": "Booking details | Booking Scheduler Benchmark",
    },
  }
  assert autocomplete_context["autocomplete_evidence"] == {
    "raw_value": "organization-title",
    "tokens": ["organization-title"],
    "section_tokens": [],
    "context_tokens": [],
    "purpose_token": "organization-title",
    "recognized_purpose": "organization title",
    "token_category": "organization",
    "is_known_token": True,
    "unknown_tokens": [],
  }


def test_bs_sem_153_matcher_rejects_semantic_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-153"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  seeded = {
    "candidate_type": "autocomplete-purpose-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4173/details",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["form_control"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["form_control"]["autocomplete"] = "name"
  clean_context = clean["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  clean_context["control"]["autocomplete"] = "name"
  clean_context["autocomplete_evidence"].update(
    {
      "raw_value": "name",
      "tokens": ["name"],
      "purpose_token": "name",
      "recognized_purpose": "full name",
      "token_category": "name",
    }
  )
  assert not matches(clean)

  legitimate_organization_title = deepcopy(seeded)
  title_primary = legitimate_organization_title["evidence"]["primary"][
    "form_control"
  ]
  title_primary.update(
    {
      "selector": "input#details-organization-title",
      "name": "organizationTitle",
      "id": "details-organization-title",
      "label": "Job title",
      "accessible_name": "Job title",
    }
  )
  title_context = legitimate_organization_title["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  title_context["control"].update(
    {
      "selector": "input#details-organization-title",
      "name": "organizationTitle",
      "id": "details-organization-title",
    }
  )
  title_context["labeling"].update(
    {
      "visible_label": "Job title",
      "computed_accessible_name": "Job title",
    }
  )
  title_context["labeling"]["label_sources"][0]["text_segments"] = [
    "Job title"
  ]
  title_context["field_purpose_evidence"].update(
    {
      "name": "organizationTitle",
      "id": "details-organization-title",
      "visible_label": "Job title",
      "computed_accessible_name": "Job title",
    }
  )
  assert not matches(legitimate_organization_title)

  missing_identity = deepcopy(seeded)
  del missing_identity["evidence"]["primary"]["form_control"]["id"]
  del missing_identity["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["control"]["id"]
  assert not matches(missing_identity)

  wrong_type_or_name = deepcopy(seeded)
  wrong_type_or_name["evidence"]["primary"]["form_control"].update(
    {"type": "email", "name": "contact"}
  )
  assert not matches(wrong_type_or_name)

  missing_purpose = deepcopy(seeded)
  del missing_purpose["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]
  assert not matches(missing_purpose)

  wrong_label = deepcopy(seeded)
  wrong_label["evidence"]["primary"]["form_control"].update(
    {"label": "Job title", "accessible_name": "Job title"}
  )
  assert not matches(wrong_label)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4173/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_154_uses_full_name_identity_and_given_name_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-154"] == _normal_configuration(
    "bs-sem-154",
    app="booking-scheduler",
    profile="booking-bs-sem-154",
  )

  variant = variants["bs-sem-154"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  autocomplete_context = candidate_evidence["supporting"][
    "autocomplete_purpose_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-154"
  assert variant["candidate_type"] == "autocomplete-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.details.fullName",
      "mutation_property": "autocomplete",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-fullName",
    "name": "fullName",
  }
  assert expected_evidence["attributes"] == {
    "tag": "input",
    "type": "text",
    "autocomplete": "given-name",
    "required": True,
    "accessible_name": "Full nameRequired",
    "label": "Full nameRequired",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "input#details-fullName",
    "tag": "input",
    "type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "autocomplete": "given-name",
    "required": True,
    "accessible_name": "Full nameRequired",
    "label": "Full nameRequired",
  }
  assert autocomplete_context["control"] == {
    "selector": "input#details-fullName",
    "tag": "input",
    "type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "autocomplete": "given-name",
    "required": True,
    "value_state": "empty",
  }
  assert autocomplete_context["labeling"] == {
    "visible_label": "Full name REQUIRED",
    "computed_accessible_name": "Full nameRequired",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Full name", "Required"],
      }
    ],
  }
  assert autocomplete_context["field_purpose_evidence"] == {
    "input_type": "text",
    "name": "fullName",
    "id": "details-fullName",
    "visible_label": "Full name REQUIRED",
    "computed_accessible_name": "Full nameRequired",
    "form_step_or_route_context": {
      "route": "/details",
      "section_heading": "Customer details",
      "title": "Booking details | Booking Scheduler Benchmark",
    },
  }
  assert autocomplete_context["autocomplete_evidence"] == {
    "raw_value": "given-name",
    "tokens": ["given-name"],
    "section_tokens": [],
    "context_tokens": [],
    "purpose_token": "given-name",
    "recognized_purpose": "given name",
    "token_category": "name",
    "is_known_token": True,
    "unknown_tokens": [],
  }


def test_bs_sem_154_matcher_rejects_semantic_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-154"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  seeded = {
    "candidate_type": "autocomplete-purpose-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4173/details",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["form_control"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["form_control"]["autocomplete"] = "name"
  clean_context = clean["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  clean_context["control"]["autocomplete"] = "name"
  clean_context["autocomplete_evidence"].update(
    {
      "raw_value": "name",
      "tokens": ["name"],
      "purpose_token": "name",
      "recognized_purpose": "full name",
    }
  )
  assert not matches(clean)

  legitimate_given_name = deepcopy(seeded)
  given_name_primary = legitimate_given_name["evidence"]["primary"][
    "form_control"
  ]
  given_name_primary.update(
    {
      "selector": "input#details-givenName",
      "name": "givenName",
      "id": "details-givenName",
      "label": "Given nameRequired",
      "accessible_name": "Given nameRequired",
    }
  )
  given_name_context = legitimate_given_name["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]
  given_name_context["control"].update(
    {
      "selector": "input#details-givenName",
      "name": "givenName",
      "id": "details-givenName",
    }
  )
  given_name_context["labeling"].update(
    {
      "visible_label": "Given name REQUIRED",
      "computed_accessible_name": "Given nameRequired",
    }
  )
  given_name_context["labeling"]["label_sources"][0]["text_segments"] = [
    "Given name",
    "Required",
  ]
  given_name_context["field_purpose_evidence"].update(
    {
      "name": "givenName",
      "id": "details-givenName",
      "visible_label": "Given name REQUIRED",
      "computed_accessible_name": "Given nameRequired",
    }
  )
  assert not matches(legitimate_given_name)

  missing_identity = deepcopy(seeded)
  del missing_identity["evidence"]["primary"]["form_control"]["id"]
  del missing_identity["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["control"]["id"]
  assert not matches(missing_identity)

  wrong_type_or_name = deepcopy(seeded)
  wrong_type_or_name["evidence"]["primary"]["form_control"].update(
    {"type": "email", "name": "contact"}
  )
  assert not matches(wrong_type_or_name)

  missing_purpose = deepcopy(seeded)
  del missing_purpose["evidence"]["supporting"][
    "autocomplete_purpose_context_v1"
  ]["field_purpose_evidence"]
  assert not matches(missing_purpose)

  wrong_label = deepcopy(seeded)
  wrong_label["evidence"]["primary"]["form_control"].update(
    {"label": "Given nameRequired", "accessible_name": "Given nameRequired"}
  )
  assert not matches(wrong_label)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4173/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_155_uses_cancellation_policy_language_and_route_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-155"] == _normal_configuration(
    "bs-sem-155",
    app="booking-scheduler",
    profile="booking-bs-sem-155",
  )

  variant = variants["bs-sem-155"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-155"
  assert variant["candidate_type"] == "language-of-parts-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.help.cancellationPolicy",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "tag": "p",
      "text": (
        "Contact the clinic at least 24 hours before your appointment if you "
        "need to cancel. Late cancellations may require a new booking."
      ),
      "root_lang": "en",
      "local_lang": "fr",
      "effective_lang": "fr",
    },
    "bucket": "language_samples",
    "primary_evidence_key": "language_sample",
    "selector_hint": '[data-testid="cancellation-policy-text"]',
    "content_markers": {
      "english": [
        (
          "Contact the clinic at least 24 hours before your appointment if "
          "you need to cancel."
        ),
        "Late cancellations may require a new booking.",
      ],
    },
  }

  seeded = {
    "candidate_type": "language-of-parts-mismatch",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4173/help",
    },
    "evidence": {
      "primary": {
        "language_sample": {
          "selector": '[data-testid="cancellation-policy-text"]',
          "tag": "p",
          "text": (
            "Contact the clinic at least 24 hours before your appointment if "
            "you need to cancel. Late cancellations may require a new booking."
          ),
          "root_lang": "en",
          "local_lang": "fr",
          "effective_lang": "fr",
        },
      },
    },
  }

  def matches(candidate):
    primary = candidate["evidence"]["primary"]["language_sample"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["language_sample"].update(
    {"local_lang": "", "effective_lang": "en"}
  )
  assert not matches(clean)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["language_sample"]["selector"] = (
    '[data-testid="rescheduling-policy-text"]'
  )
  assert not matches(wrong_target)

  legitimate_french = deepcopy(seeded)
  legitimate_french["evidence"]["primary"]["language_sample"]["text"] = (
    "Contactez la clinique au moins 24 heures avant votre rendez-vous."
  )
  assert not matches(legitimate_french)

  wrong_root = deepcopy(seeded)
  wrong_root["evidence"]["primary"]["language_sample"]["root_lang"] = "de"
  assert not matches(wrong_root)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/details", "url": "http://127.0.0.1:4173/details"}
  )
  assert not matches(wrong_route)


def test_bs_sem_156_uses_confirmation_message_language_and_route_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-156"] == _normal_configuration(
    "bs-sem-156",
    app="booking-scheduler",
    profile="booking-bs-sem-156",
  )

  variant = variants["bs-sem-156"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-156"
  assert variant["candidate_type"] == "language-of-parts-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.confirmation.successMessage",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "tag": "p",
      "text": (
        "Your booking is complete. A confirmation has been prepared for the "
        "contact details below."
      ),
      "root_lang": "en",
      "local_lang": "es",
      "effective_lang": "es",
    },
    "bucket": "language_samples",
    "primary_evidence_key": "language_sample",
    "selector_hint": '[data-testid="confirmation-message"]',
    "content_markers": {
      "english": [
        "Your booking is complete.",
        "A confirmation has been prepared for the contact details below.",
      ],
    },
  }

  seeded = {
    "candidate_type": "language-of-parts-mismatch",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4173/confirmation",
    },
    "evidence": {
      "primary": {
        "language_sample": {
          "selector": '[data-testid="confirmation-message"]',
          "tag": "p",
          "text": (
            "Your booking is complete. A confirmation has been prepared for "
            "the contact details below."
          ),
          "root_lang": "en",
          "local_lang": "es",
          "effective_lang": "es",
        },
      },
    },
  }

  def matches(candidate):
    primary = candidate["evidence"]["primary"]["language_sample"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["language_sample"].update(
    {"local_lang": "", "effective_lang": "en"}
  )
  assert not matches(clean)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["language_sample"]["selector"] = (
    '[data-testid="confirmation-reference"]'
  )
  assert not matches(wrong_target)

  legitimate_spanish = deepcopy(seeded)
  legitimate_spanish["evidence"]["primary"]["language_sample"]["text"] = (
    "Su reserva esta completa."
  )
  assert not matches(legitimate_spanish)

  wrong_root = deepcopy(seeded)
  wrong_root["evidence"]["primary"]["language_sample"]["root_lang"] = "fr"
  assert not matches(wrong_root)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/help", "url": "http://127.0.0.1:4173/help"}
  )
  assert not matches(wrong_route)

  matching_variant_ids = []
  primary = seeded["evidence"]["primary"]["language_sample"]
  for candidate_variant in variants.values():
    if candidate_variant["candidate_type"] != "language-of-parts-mismatch":
      continue
    candidate_evidence = candidate_variant["expected_evidence"]
    candidate_routes = candidate_variant["expected_state"].get("routes", [])
    if all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=seeded,
        ),
        _candidate_matches_expected_evidence(seeded, candidate_evidence),
        _candidate_route_matches(seeded, candidate_routes),
      )
    ):
      matching_variant_ids.append(candidate_variant["variant_id"])

  assert matching_variant_ids == ["bs-sem-156"]


def test_bs_sem_157_uses_preparation_instructions_language_and_route_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-157"] == _normal_configuration(
    "bs-sem-157",
    app="booking-scheduler",
    profile="booking-bs-sem-157",
  )

  variant = variants["bs-sem-157"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-157"
  assert variant["candidate_type"] == "language-of-parts-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.help.preparationInstructions",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "tag": "p",
      "text": (
        "Arrive 10 minutes early and bring any documents or notes relevant "
        "to the service you selected."
      ),
      "root_lang": "en",
      "local_lang": "de",
      "effective_lang": "de",
    },
    "bucket": "language_samples",
    "primary_evidence_key": "language_sample",
    "selector_hint": '[data-testid="preparation-instructions-text"]',
    "content_markers": {
      "english": [
        "Arrive 10 minutes early",
        "bring any documents or notes relevant to the service you selected.",
      ],
    },
  }

  seeded = {
    "candidate_type": "language-of-parts-mismatch",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4173/help",
    },
    "evidence": {
      "primary": {
        "language_sample": {
          "selector": '[data-testid="preparation-instructions-text"]',
          "tag": "p",
          "text": (
            "Arrive 10 minutes early and bring any documents or notes "
            "relevant to the service you selected."
          ),
          "root_lang": "en",
          "local_lang": "de",
          "effective_lang": "de",
        },
      },
    },
  }

  def matches(candidate):
    primary = candidate["evidence"]["primary"]["language_sample"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["language_sample"].update(
    {"local_lang": "", "effective_lang": "en"}
  )
  assert not matches(clean)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["language_sample"]["selector"] = (
    '[data-testid="cancellation-policy-text"]'
  )
  assert not matches(wrong_target)

  legitimate_german = deepcopy(seeded)
  legitimate_german["evidence"]["primary"]["language_sample"]["text"] = (
    "Kommen Sie 10 Minuten fruher und bringen Sie relevante Unterlagen mit."
  )
  assert not matches(legitimate_german)

  wrong_root = deepcopy(seeded)
  wrong_root["evidence"]["primary"]["language_sample"]["root_lang"] = "fr"
  assert not matches(wrong_root)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/confirmation", "url": "http://127.0.0.1:4173/confirmation"}
  )
  assert not matches(wrong_route)

  missing_text = deepcopy(seeded)
  missing_text["evidence"]["primary"]["language_sample"].pop("text")
  assert not matches(missing_text)

  matching_variant_ids = []
  primary = seeded["evidence"]["primary"]["language_sample"]
  for candidate_variant in variants.values():
    if candidate_variant["candidate_type"] != "language-of-parts-mismatch":
      continue
    candidate_evidence = candidate_variant["expected_evidence"]
    candidate_routes = candidate_variant["expected_state"].get("routes", [])
    if all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=seeded,
        ),
        _candidate_matches_expected_evidence(seeded, candidate_evidence),
        _candidate_route_matches(seeded, candidate_routes),
      )
    ):
      matching_variant_ids.append(candidate_variant["variant_id"])

  assert matching_variant_ids == ["bs-sem-157"]


def test_bs_sem_158_uses_arrival_instructions_language_and_route_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-158"] == _normal_configuration(
    "bs-sem-158",
    app="booking-scheduler",
    profile="booking-bs-sem-158",
  )

  variant = variants["bs-sem-158"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-158"
  assert variant["candidate_type"] == "language-of-parts-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.help.arrivalInstructions",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "tag": "p",
      "text": (
        "Use the Cedar Lane entrance and check in at reception on the "
        "ground floor."
      ),
      "root_lang": "en",
      "local_lang": "it",
      "effective_lang": "it",
    },
    "bucket": "language_samples",
    "primary_evidence_key": "language_sample",
    "selector_hint": '[data-testid="arrival-instructions-text"]',
    "content_markers": {
      "english": [
        "Use the Cedar Lane entrance",
        "check in at reception on the ground floor.",
      ],
    },
  }

  seeded = {
    "candidate_type": "language-of-parts-mismatch",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4173/help",
    },
    "evidence": {
      "primary": {
        "language_sample": {
          "selector": '[data-testid="arrival-instructions-text"]',
          "tag": "p",
          "text": (
            "Use the Cedar Lane entrance and check in at reception on the "
            "ground floor."
          ),
          "root_lang": "en",
          "local_lang": "it",
          "effective_lang": "it",
        },
      },
    },
  }

  def matches(candidate):
    primary = candidate["evidence"]["primary"]["language_sample"]
    return all(
      (
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_route_matches(candidate, expected_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["language_sample"].update(
    {"local_lang": "", "effective_lang": "en"}
  )
  assert not matches(clean)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["language_sample"]["selector"] = (
    '[data-testid="preparation-instructions-text"]'
  )
  assert not matches(wrong_target)

  legitimate_italian = deepcopy(seeded)
  legitimate_italian["evidence"]["primary"]["language_sample"]["text"] = (
    "Usa l'ingresso di Cedar Lane e registrati alla reception al piano terra."
  )
  assert not matches(legitimate_italian)

  wrong_root = deepcopy(seeded)
  wrong_root["evidence"]["primary"]["language_sample"]["root_lang"] = "de"
  assert not matches(wrong_root)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/confirmation", "url": "http://127.0.0.1:4173/confirmation"}
  )
  assert not matches(wrong_route)

  missing_text = deepcopy(seeded)
  missing_text["evidence"]["primary"]["language_sample"].pop("text")
  assert not matches(missing_text)

  missing_local_lang = deepcopy(seeded)
  missing_local_lang["evidence"]["primary"]["language_sample"].pop("local_lang")
  assert not matches(missing_local_lang)

  matching_variant_ids = []
  primary = seeded["evidence"]["primary"]["language_sample"]
  for candidate_variant in variants.values():
    if candidate_variant["candidate_type"] != "language-of-parts-mismatch":
      continue
    candidate_evidence = candidate_variant["expected_evidence"]
    candidate_routes = candidate_variant["expected_state"].get("routes", [])
    if all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=seeded,
        ),
        _candidate_matches_expected_evidence(seeded, candidate_evidence),
        _candidate_route_matches(seeded, candidate_routes),
      )
    ):
      matching_variant_ids.append(candidate_variant["variant_id"])

  assert matching_variant_ids == ["bs-sem-158"]


def test_bs_sem_159_uses_help_page_language_and_english_content_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-159"] == _normal_configuration(
    "bs-sem-159",
    app="booking-scheduler",
    profile="booking-bs-sem-159",
  )

  variant = variants["bs-sem-159"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-159"
  assert variant["candidate_type"] == "lang-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.page.help",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "html_lang": "de",
      "document_lang": "de",
      "title": "Help & policies | Booking Scheduler Benchmark",
    },
    "attribute_contains": {"body_text_sample": "Help & policies"},
    "bucket": "page",
    "candidate_evidence": {
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "de",
            "document_lang": "de",
            "route": "/help",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
    "content_markers": {
      "english": [
        "Help & policies",
        "Cancellation and rescheduling",
        "Preparing for your appointment",
        "Directions",
      ],
    },
  }

  seeded = {
    "candidate_type": "lang-mismatch",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4173/help",
    },
    "evidence": {
      "primary": {
        "page": {
          "url": "http://127.0.0.1:4173/help",
          "title": "Help & policies | Booking Scheduler Benchmark",
          "document_lang": "de",
          "html_lang": "de",
          "body_text_sample": (
            "Booking Scheduler Benchmark Help & policies Cancellation and "
            "rescheduling Preparing for your appointment Directions"
          ),
        },
      },
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "de",
            "document_lang": "de",
            "title": "Help & policies | Booking Scheduler Benchmark",
            "route": "/help",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
  }

  def matches(candidate, candidate_variant=variant):
    candidate_evidence = candidate_variant["expected_evidence"]
    candidate_routes = candidate_variant["expected_state"].get("routes", [])
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=candidate,
        ),
        _candidate_matches_expected_evidence(candidate, candidate_evidence),
        _candidate_route_matches(candidate, candidate_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["page"].update(
    {"document_lang": "en", "html_lang": "en"}
  )
  clean["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "declared_page_language"
  ].update({"document_lang": "en", "html_lang": "en"})
  assert not matches(clean)

  wrong_content = deepcopy(seeded)
  wrong_content["evidence"]["primary"]["page"]["body_text_sample"] = (
    "Hilfe und Richtlinien Stornierung und Umbuchung"
  )
  assert not matches(wrong_content)

  wrong_language_hint = deepcopy(seeded)
  wrong_language_hint["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ]["strongest_marker_language_hint"] = "de"
  assert not matches(wrong_language_hint)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["primary"]["page"]["title"] = (
    "Services | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/services", "url": "http://127.0.0.1:4173/services"}
  )
  assert not matches(wrong_route)

  missing_hint = deepcopy(seeded)
  missing_hint["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ].pop("strongest_marker_language_hint")
  assert not matches(missing_hint)

  matching_variant_ids = [
    candidate_variant["variant_id"]
    for candidate_variant in variants.values()
    if candidate_variant["candidate_type"] == "lang-mismatch"
    and matches(seeded, candidate_variant)
  ]
  assert matching_variant_ids == ["bs-sem-159"]


def test_bs_sem_160_uses_confirmation_page_language_and_english_content_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-160"] == _normal_configuration(
    "bs-sem-160",
    app="booking-scheduler",
    profile="booking-bs-sem-160",
  )

  variant = variants["bs-sem-160"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]

  assert variant["profile"] == "booking-bs-sem-160"
  assert variant["candidate_type"] == "lang-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.page.confirmation",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "html_lang": "es",
      "document_lang": "es",
      "title": "Booking confirmed | Booking Scheduler Benchmark",
    },
    "attribute_contains": {"body_text_sample": "Booking confirmed"},
    "bucket": "page",
    "candidate_evidence": {
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "es",
            "document_lang": "es",
            "route": "/confirmation",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
    "content_markers": {
      "english": [
        "Booking confirmed",
        "Your appointment is confirmed",
        "Confirmed booking",
        "Contact details",
        "Book another appointment",
      ],
    },
  }

  seeded = {
    "candidate_type": "lang-mismatch",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4173/confirmation",
    },
    "evidence": {
      "primary": {
        "page": {
          "url": "http://127.0.0.1:4173/confirmation",
          "title": "Booking confirmed | Booking Scheduler Benchmark",
          "document_lang": "es",
          "html_lang": "es",
          "body_text_sample": (
            "Booking confirmed Your appointment is confirmed Confirmed booking "
            "Contact details Book another appointment"
          ),
        },
      },
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "es",
            "document_lang": "es",
            "title": "Booking confirmed | Booking Scheduler Benchmark",
            "route": "/confirmation",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
  }

  def matches(candidate, candidate_variant=variant):
    candidate_evidence = candidate_variant["expected_evidence"]
    candidate_routes = candidate_variant["expected_state"].get("routes", [])
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=candidate,
        ),
        _candidate_matches_expected_evidence(candidate, candidate_evidence),
        _candidate_route_matches(candidate, candidate_routes),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=True,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["page"].update(
    {"document_lang": "en", "html_lang": "en"}
  )
  clean["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "declared_page_language"
  ].update({"document_lang": "en", "html_lang": "en"})
  assert not matches(clean)

  genuine_spanish = deepcopy(seeded)
  genuine_spanish["evidence"]["primary"]["page"]["body_text_sample"] = (
    "Reserva confirmada Su cita está confirmada Detalles de contacto"
  )
  genuine_spanish["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ]["strongest_marker_language_hint"] = "es"
  assert not matches(genuine_spanish)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["primary"]["page"]["title"] = (
    "Review appointment | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/review", "url": "http://127.0.0.1:4173/review"}
  )
  assert not matches(wrong_route)

  missing_hint = deepcopy(seeded)
  missing_hint["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ].pop("strongest_marker_language_hint")
  assert not matches(missing_hint)

  missing_lang = deepcopy(seeded)
  missing_lang["evidence"]["primary"]["page"].pop("html_lang")
  assert not matches(missing_lang)

  matching_variant_ids = [
    candidate_variant["variant_id"]
    for candidate_variant in variants.values()
    if candidate_variant["candidate_type"] == "lang-mismatch"
    and matches(seeded, candidate_variant)
  ]
  assert matching_variant_ids == ["bs-sem-160"]


def test_bs_sem_161_uses_details_page_language_and_english_content_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-161"] == _normal_configuration(
    "bs-sem-161",
    app="booking-scheduler",
    profile="booking-bs-sem-161",
  )

  variant = variants["bs-sem-161"]
  expected_evidence = variant["expected_evidence"]

  assert variant["profile"] == "booking-bs-sem-161"
  assert variant["candidate_type"] == "lang-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "routes": ["/details"],
    "benchmark_state_ids": ["BS-S003"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.page.details",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "html_lang": "de",
      "document_lang": "de",
      "title": "Booking details | Booking Scheduler Benchmark",
    },
    "attribute_contains": {"body_text_sample": "Booking details"},
    "bucket": "page",
    "candidate_evidence": {
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "de",
            "document_lang": "de",
            "route": "/details",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
    "content_markers": {
      "english": [
        "Booking details",
        "Enter required customer details for the selected appointment",
        "Customer details",
        "Full name",
        "Continue to review",
      ],
    },
  }

  seeded = {
    "candidate_type": "lang-mismatch",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4173/details",
      "benchmark_state_id": "BS-S003",
    },
    "evidence": {
      "primary": {
        "page": {
          "url": "http://127.0.0.1:4173/details",
          "title": "Booking details | Booking Scheduler Benchmark",
          "document_lang": "de",
          "html_lang": "de",
          "body_text_sample": (
            "Booking details Enter required customer details for the selected "
            "appointment Customer details Full name Email Phone Continue to review"
          ),
        },
      },
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "de",
            "document_lang": "de",
            "title": "Booking details | Booking Scheduler Benchmark",
            "route": "/details",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
  }

  def matches(candidate, candidate_variant=variant):
    candidate_evidence = candidate_variant["expected_evidence"]
    expected_state = candidate_variant["expected_state"]
    candidate_routes = expected_state.get("routes", [])
    candidate_benchmark_states = expected_state.get("benchmark_state_ids", [])
    route_matches = _candidate_route_matches(candidate, candidate_routes)
    benchmark_matches = (
      candidate["state_context"].get("benchmark_state_id")
      in candidate_benchmark_states
    )
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=candidate,
        ),
        _candidate_matches_expected_evidence(candidate, candidate_evidence),
        route_matches,
        _state_matches_expected_constraints(
          has_routes=bool(candidate_routes),
          route_matches=route_matches,
          has_benchmark_state_ids=bool(candidate_benchmark_states),
          benchmark_matches=benchmark_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["page"].update(
    {"document_lang": "en", "html_lang": "en"}
  )
  clean["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "declared_page_language"
  ].update({"document_lang": "en", "html_lang": "en"})
  assert not matches(clean)

  genuine_german = deepcopy(seeded)
  genuine_german["evidence"]["primary"]["page"]["body_text_sample"] = (
    "Buchungsdetails Geben Sie die erforderlichen Kundendaten ein"
  )
  genuine_german["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ]["strongest_marker_language_hint"] = "de"
  assert not matches(genuine_german)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["primary"]["page"]["title"] = (
    "Schedule appointment | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/schedule", "url": "http://127.0.0.1:4173/schedule"}
  )
  assert not matches(wrong_route)

  wrong_state = deepcopy(seeded)
  wrong_state["state_context"]["benchmark_state_id"] = "BS-S002"
  assert not matches(wrong_state)

  missing_hint = deepcopy(seeded)
  missing_hint["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ].pop("strongest_marker_language_hint")
  assert not matches(missing_hint)

  missing_lang = deepcopy(seeded)
  missing_lang["evidence"]["primary"]["page"].pop("html_lang")
  assert not matches(missing_lang)

  matching_variant_ids = [
    candidate_variant["variant_id"]
    for candidate_variant in variants.values()
    if candidate_variant["candidate_type"] == "lang-mismatch"
    and matches(seeded, candidate_variant)
  ]
  assert matching_variant_ids == ["bs-sem-161"]


def test_bs_sem_162_uses_review_page_language_and_english_content_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-162"] == _normal_configuration(
    "bs-sem-162",
    app="booking-scheduler",
    profile="booking-bs-sem-162",
  )

  variant = variants["bs-sem-162"]
  expected_evidence = variant["expected_evidence"]

  assert variant["profile"] == "booking-bs-sem-162"
  assert variant["candidate_type"] == "lang-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "routes": ["/review"],
    "benchmark_state_ids": ["BS-S004"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "lang",
      "subject": "booking.page.review",
    }
  ]
  assert expected_evidence == {
    "attributes": {
      "html_lang": "fr",
      "document_lang": "fr",
      "title": "Review appointment | Booking Scheduler Benchmark",
    },
    "attribute_contains": {"body_text_sample": "Review appointment"},
    "bucket": "page",
    "candidate_evidence": {
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "fr",
            "document_lang": "fr",
            "route": "/review",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
    "content_markers": {
      "english": [
        "Review appointment",
        "Review only. No appointment has been confirmed yet",
        "Review appointment details",
        "Customer details",
      ],
    },
  }

  seeded = {
    "candidate_type": "lang-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4173/review",
      "benchmark_state_id": "BS-S004",
    },
    "evidence": {
      "primary": {
        "page": {
          "url": "http://127.0.0.1:4173/review",
          "title": "Review appointment | Booking Scheduler Benchmark",
          "document_lang": "fr",
          "html_lang": "fr",
          "body_text_sample": (
            "Review appointment Review only. No appointment has been confirmed "
            "yet Review appointment details Customer details"
          ),
        },
      },
      "supporting": {
        "lang_mismatch_context_v1": {
          "declared_page_language": {
            "html_lang": "fr",
            "document_lang": "fr",
            "title": "Review appointment | Booking Scheduler Benchmark",
            "route": "/review",
          },
          "page_text_evidence": {
            "strongest_marker_language_hint": "en",
          },
        },
      },
    },
  }

  def matches(candidate, candidate_variant=variant):
    candidate_evidence = candidate_variant["expected_evidence"]
    expected_state = candidate_variant["expected_state"]
    candidate_routes = expected_state.get("routes", [])
    candidate_benchmark_states = expected_state.get("benchmark_state_ids", [])
    route_matches = _candidate_route_matches(candidate, candidate_routes)
    benchmark_matches = (
      candidate["state_context"].get("benchmark_state_id")
      in candidate_benchmark_states
    )
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        _element_matches_expected(
          primary,
          candidate_evidence,
          record=candidate,
        ),
        _candidate_matches_expected_evidence(candidate, candidate_evidence),
        route_matches,
        _state_matches_expected_constraints(
          has_routes=bool(candidate_routes),
          route_matches=route_matches,
          has_benchmark_state_ids=bool(candidate_benchmark_states),
          benchmark_matches=benchmark_matches,
        ),
      )
    )

  assert matches(seeded)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["page"].update(
    {"document_lang": "en", "html_lang": "en"}
  )
  clean["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "declared_page_language"
  ].update({"document_lang": "en", "html_lang": "en"})
  assert not matches(clean)

  genuine_french = deepcopy(seeded)
  genuine_french["evidence"]["primary"]["page"]["body_text_sample"] = (
    "Verifier le rendez-vous Aucun rendez-vous n'a encore ete confirme"
  )
  genuine_french["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ]["strongest_marker_language_hint"] = "fr"
  assert not matches(genuine_french)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["primary"]["page"]["title"] = (
    "Booking details | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"].update(
    {"route": "/details", "url": "http://127.0.0.1:4173/details"}
  )
  assert not matches(wrong_route)

  wrong_state = deepcopy(seeded)
  wrong_state["state_context"]["benchmark_state_id"] = "BS-S003"
  assert not matches(wrong_state)

  missing_hint = deepcopy(seeded)
  missing_hint["evidence"]["supporting"]["lang_mismatch_context_v1"][
    "page_text_evidence"
  ].pop("strongest_marker_language_hint")
  assert not matches(missing_hint)

  missing_lang = deepcopy(seeded)
  missing_lang["evidence"]["primary"]["page"].pop("html_lang")
  assert not matches(missing_lang)

  matching_variant_ids = [
    candidate_variant["variant_id"]
    for candidate_variant in variants.values()
    if candidate_variant["candidate_type"] == "lang-mismatch"
    and matches(seeded, candidate_variant)
  ]
  assert matching_variant_ids == ["bs-sem-162"]


def test_bs_sem_130_uses_accessibility_textarea_identity_and_native_phone_label_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-130"] == _normal_configuration(
    "bs-sem-130",
    app="booking-scheduler",
    profile="booking-bs-sem-130",
  )

  variant = variants["bs-sem-130"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  form_label_context = candidate_evidence["supporting"][
    "form_label_context_v1"
  ]

  assert variant["profile"] == "booking-bs-sem-130"
  assert variant["candidate_type"] == "form-label-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "labelText",
      "subject": "booking.details.accessibilityNeeds",
    }
  ]
  assert expected_evidence["control"] == {
    "id": "details-accessibilityNeeds",
    "name": "accessibilityNeeds",
  }
  assert expected_evidence["attributes"] == {
    "tag": "textarea",
    "required": False,
    "aria_describedby": "details-accessibilityNeeds-hint",
    "placeholder": "Accessibility needs, preparation notes, or special requests",
    "accessible_name": "PhoneOptional",
    "label": "PhoneOptional",
  }
  assert candidate_evidence["primary"]["form_control"] == {
    "selector": "textarea#details-accessibilityNeeds",
    "tag": "textarea",
    "name": "accessibilityNeeds",
    "id": "details-accessibilityNeeds",
    "placeholder": "Accessibility needs, preparation notes, or special requests",
    "required": False,
    "aria_describedby": "details-accessibilityNeeds-hint",
    "accessible_name": "PhoneOptional",
    "label": "PhoneOptional",
  }
  assert form_label_context["labeling"] == {
    "visible_label": "Phone OPTIONAL",
    "computed_accessible_name": "PhoneOptional",
    "label_sources": [
      {
        "relationship_type": "labels",
        "method": "for",
        "text_segments": ["Phone", "Optional"],
      }
    ],
    "visible_label_in_accessible_name": True,
  }
  assert form_label_context["field_purpose_evidence"] == {
    "name": "accessibilityNeeds",
    "id": "details-accessibilityNeeds",
    "placeholder": "Accessibility needs, preparation notes, or special requests",
    "descriptions": [
      {
        "selector": "p#details-accessibilityNeeds-hint",
        "text": (
          "Share accessibility needs, preparation notes, or special requests "
          "for this appointment."
        ),
        "relationship_type": "describes",
        "method": "aria-describedby",
      }
    ],
    "form_step_or_route_context": {"route": "/details"},
  }


def test_bs_sem_117_uses_selected_slot_state_and_explicit_false_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-117"] == _normal_configuration(
    "bs-sem-117",
    app="booking-scheduler",
    profile="booking-bs-sem-117",
  )

  variant = variants["bs-sem-117"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-117"
  assert variant["candidate_type"] == "aria-state-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "ariaPressed",
      "subject": "booking.schedule.slot.0900",
    }
  ]
  assert expected_evidence["attributes"] == {
    "tag": "button",
    "text": "09:00 Selected",
    "accessible_name": "09:00 Selected",
  }
  assert expected_evidence["state_attributes"] == {
    "aria_pressed": "false",
  }
  assert candidate_evidence["primary"]["aria_state"] == {
    "bucket": "buttons",
    "tag": "button",
    "text": "09:00 Selected",
    "accessible_name": "09:00 Selected",
    "state_attributes": {"aria_pressed": "false"},
  }


def test_bs_sem_135_uses_unselected_slot_state_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-135"] == _normal_configuration(
    "bs-sem-135",
    app="booking-scheduler",
    profile="booking-bs-sem-135",
  )

  variant = variants["bs-sem-135"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-135"
  assert variant["candidate_type"] == "aria-state-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "ariaPressed",
      "subject": "booking.schedule.slot.1300",
    }
  ]
  assert expected_evidence["attributes"] == {
    "tag": "button",
    "text": "13:00 Available",
    "accessible_name": "13:00 Available",
  }
  assert expected_evidence["state_attributes"] == {
    "aria_pressed": "true",
  }
  assert candidate_evidence["primary"]["aria_state"] == {
    "bucket": "buttons",
    "tag": "button",
    "text": "13:00 Available",
    "accessible_name": "13:00 Available",
    "state_attributes": {"aria_pressed": "true"},
  }


def test_bs_sem_136_uses_schedule_current_item_and_progress_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-136"
  )

  assert configurations["booking-bs-sem-136"] == _normal_configuration(
    "bs-sem-136",
    app="booking-scheduler",
    profile="booking-bs-sem-136",
  )
  assert variant["profile"] == "booking-bs-sem-136"
  assert variant["candidate_type"] == "aria-state-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "ariaCurrent",
      "subject": "booking.progress.schedule",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="booking-progress-schedule"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "li",
    "text": "Schedule Current step",
    "accessible_name": "Schedule Current step",
  }
  assert expected_evidence["state_attributes"] == {
    "aria_current": "false",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["structure"] == {
    "parent_tag": "ol",
    "nearest_landmark": {
      "tag": "nav",
      "accessible_name": "Booking progress",
    },
    "nearest_heading": {
      "tag": "h2",
      "text": "Booking progress",
    },
  }
  aria_context = supporting["aria_state_context_v1"]
  assert aria_context["declared_state"] == {"aria_current": "false"}
  assert aria_context["current_item_context"]["current_item"] == {
    "tag": "li",
    "text": "Schedule Current step",
    "accessible_name": "Schedule Current step",
    "state_attributes": {"aria_current": "false"},
  }
  assert [
    item["text"]
    for item in aria_context["current_item_context"]["peer_items"]
  ] == [
    "Service Completed",
    "Details Not available",
    "Review Not available",
    "Confirmation Not available",
  ]
  assert aria_context["local_context"] == {
    "parent_text": (
      "ServiceCompletedScheduleCurrent stepDetailsNot available"
      "ReviewNot availableConfirmationNot available"
    ),
    "section_heading": "Booking progress",
  }


def test_bs_sem_136_matcher_rejects_state_and_progress_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-136"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "aria-state-mismatch",
    "state_context": {
      "route": "/schedule",
      "url": "http://127.0.0.1:4174/schedule",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["aria_state"]["selector"] = (
    '[data-testid="booking-progress-schedule"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["aria_state"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def aria_context(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["aria_state_context_v1"]

  assert matches(seeded)

  clean_state = deepcopy(seeded)
  clean_state["evidence"]["primary"]["aria_state"]["state_attributes"] = {
    "aria_current": "step"
  }
  aria_context(clean_state)["declared_state"] = {"aria_current": "step"}
  aria_context(clean_state)["associated_element"]["state_attributes"] = {
    "aria_current": "step"
  }
  aria_context(clean_state)["current_item_context"]["current_item"][
    "state_attributes"
  ] = {"aria_current": "step"}
  assert not matches(clean_state)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["aria_state"]["selector"] = (
    '[data-testid="booking-progress-confirmation"]'
  )
  assert not matches(wrong_target)

  missing_current_context = deepcopy(seeded)
  del aria_context(missing_current_context)["current_item_context"]
  assert not matches(missing_current_context)

  wrong_heading = deepcopy(seeded)
  aria_context(wrong_heading)["current_item_context"]["headings"][0]["text"] = (
    "Booking details"
  )
  assert not matches(wrong_heading)

  wrong_landmark = deepcopy(seeded)
  wrong_landmark["evidence"]["supporting"]["structure"]["nearest_landmark"][
    "accessible_name"
  ] = "Current booking summary"
  assert not matches(wrong_landmark)

  wrong_visible_state = deepcopy(seeded)
  wrong_visible_state["evidence"]["primary"]["aria_state"]["text"] = (
    "Schedule Not current"
  )
  assert not matches(wrong_visible_state)

  wrong_style = deepcopy(seeded)
  aria_context(wrong_style)["rendered_state_observations"]["computed_style"][
    "background_color"
  ] = "rgba(0, 0, 0, 0)"
  assert not matches(wrong_style)

  missing_service_peer = deepcopy(seeded)
  aria_context(missing_service_peer)["current_item_context"]["peer_items"] = (
    aria_context(missing_service_peer)["current_item_context"]["peer_items"][1:]
  )
  assert not matches(missing_service_peer)

  contradictory_progress = deepcopy(seeded)
  progress_context = aria_context(contradictory_progress)
  progress_context["current_item_context"]["peer_items"][1]["text"] = (
    "Details Available"
  )
  progress_context["local_context"]["parent_text"] = (
    "ServiceCompletedScheduleCurrent stepDetailsAvailable"
    "ReviewNot availableConfirmationNot available"
  )
  assert not matches(contradictory_progress)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_137_uses_unavailable_confirmation_and_current_review_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-137"
  )

  assert configurations["booking-bs-sem-137"] == _normal_configuration(
    "bs-sem-137",
    app="booking-scheduler",
    profile="booking-bs-sem-137",
  )
  assert variant["profile"] == "booking-bs-sem-137"
  assert variant["candidate_type"] == "aria-state-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "ariaCurrent",
      "subject": "booking.progress.confirmation",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="booking-progress-confirmation"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "li",
    "text": "Confirmation Not available",
    "accessible_name": "Confirmation Not available",
  }
  assert expected_evidence["state_attributes"] == {
    "aria_current": "step",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["structure"] == {
    "parent_tag": "ol",
    "nearest_landmark": {
      "tag": "nav",
      "accessible_name": "Booking progress",
    },
    "nearest_heading": {
      "tag": "h2",
      "text": "Booking progress",
    },
  }
  aria_context = supporting["aria_state_context_v1"]
  assert aria_context["declared_state"] == {"aria_current": "step"}
  assert aria_context["current_item_context"]["current_item"] == {
    "tag": "li",
    "text": "Confirmation Not available",
    "accessible_name": "Confirmation Not available",
    "state_attributes": {"aria_current": "step"},
  }
  assert [
    item["text"]
    for item in aria_context["current_item_context"]["peer_items"]
  ] == [
    "Service Completed",
    "Schedule Completed",
  ]
  assert aria_context["local_context"] == {
    "nearby_text": "ReviewCurrent step",
    "parent_text": (
      "ServiceCompletedScheduleCompletedDetailsCompleted"
      "ReviewCurrent stepConfirmationNot available"
    ),
    "section_heading": "Booking progress",
  }


def test_bs_sem_137_matcher_rejects_confirmation_and_review_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-137"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "aria-state-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["aria_state"]["selector"] = (
    '[data-testid="booking-progress-confirmation"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["aria_state"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def aria_context(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["aria_state_context_v1"]

  assert matches(seeded)

  clean_state = deepcopy(seeded)
  clean_state["evidence"]["primary"]["aria_state"]["state_attributes"] = {}
  aria_context(clean_state)["declared_state"] = {}
  aria_context(clean_state)["associated_element"]["state_attributes"] = {}
  aria_context(clean_state)["current_item_context"]["current_item"][
    "state_attributes"
  ] = {}
  assert not matches(clean_state)

  genuine_review = deepcopy(seeded)
  genuine_review["evidence"]["primary"]["aria_state"]["selector"] = (
    '[data-testid="booking-progress-review"]'
  )
  genuine_review["evidence"]["primary"]["aria_state"]["text"] = (
    "Review Current step"
  )
  assert not matches(genuine_review)

  missing_current_context = deepcopy(seeded)
  del aria_context(missing_current_context)["current_item_context"]
  assert not matches(missing_current_context)

  wrong_heading = deepcopy(seeded)
  aria_context(wrong_heading)["current_item_context"]["headings"][0]["text"] = (
    "Booking confirmed"
  )
  assert not matches(wrong_heading)

  wrong_landmark = deepcopy(seeded)
  wrong_landmark["evidence"]["supporting"]["structure"]["nearest_landmark"][
    "accessible_name"
  ] = "Current booking summary"
  assert not matches(wrong_landmark)

  available_confirmation = deepcopy(seeded)
  available_confirmation["evidence"]["primary"]["aria_state"]["text"] = (
    "Confirmation Available"
  )
  assert not matches(available_confirmation)

  wrong_style = deepcopy(seeded)
  aria_context(wrong_style)["rendered_state_observations"]["computed_style"][
    "background_color"
  ] = "rgb(233, 244, 243)"
  assert not matches(wrong_style)

  review_not_current = deepcopy(seeded)
  context = aria_context(review_not_current)
  context["local_context"]["nearby_text"] = "ReviewAvailable"
  context["local_context"]["parent_text"] = (
    "ServiceCompletedScheduleCompletedDetailsCompleted"
    "ReviewAvailableConfirmationNot available"
  )
  assert not matches(review_not_current)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = (
    "http://127.0.0.1:4174/confirmation"
  )
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_141_uses_general_navigation_identity_and_scoped_help_link():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-141"
  )

  assert configurations["booking-bs-sem-141"] == _normal_configuration(
    "bs-sem-141",
    app="booking-scheduler",
    profile="booking-bs-sem-141",
  )
  assert variant["profile"] == "booking-bs-sem-141"
  assert variant["candidate_type"] == "landmark-purpose-mismatch"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S001"],
    "routes": ["/services"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.navigation.general",
      "mutation_property": "accessibleName",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="general-navigation"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "nav",
    "text": "Help & policies",
    "accessible_name": "Booking progress",
    "aria_label": "Booking progress",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["landmark_identity_v1"] == {
    "schema_version": "landmark_identity_v1",
    "tag": "nav",
    "possible_exposed_role": "navigation",
    "accessible_name": "Booking progress",
    "label_source": "aria-label",
    "aria_label": "Booking progress",
  }
  assert supporting["landmark_scoped_content_v1"] == {
    "schema_version": "landmark_scoped_content_v1",
    "label_text": "Booking progress",
    "contained_content_excerpt": "Help & policies",
    "contained_links": [
      {
        "kind": "link",
        "bucket": "links",
        "tag": "a",
        "text": "Help & policies",
      }
    ],
    "content_counts": {"links": 1},
  }


def test_bs_sem_141_matcher_rejects_landmark_identity_and_context_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-141"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "landmark-purpose-mismatch",
    "state_context": {
      "route": "/services",
      "url": "http://127.0.0.1:4174/services",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["landmark"]["selector"] = "nav:nth-of-type(1)"
  seeded["evidence"]["dom_snippets"] = [
    {
      "selector": "nav:nth-of-type(1)",
      "html": (
        '<nav aria-label="Booking progress" '
        'data-testid="general-navigation"><a href="/help">'
        "Help &amp; policies</a></nav>"
      ),
    }
  ]

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["landmark"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def identity(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_identity_v1"]

  def scoped(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_scoped_content_v1"]

  assert matches(seeded)

  clean_name = deepcopy(seeded)
  clean_name["evidence"]["primary"]["landmark"]["accessible_name"] = (
    "General navigation"
  )
  assert not matches(clean_name)

  genuine_progress = deepcopy(seeded)
  genuine_progress["evidence"]["dom_snippets"][0]["html"] = (
    '<nav aria-label="Booking progress" data-testid="booking-progress">'
    "Booking progress</nav>"
  )
  assert not matches(genuine_progress)

  missing_help_link = deepcopy(seeded)
  scoped(missing_help_link)["contained_links"] = []
  assert not matches(missing_help_link)

  unrelated_link = deepcopy(seeded)
  scoped(unrelated_link)["contained_links"][0]["text"] = "Service"
  assert not matches(unrelated_link)

  wrong_role = deepcopy(seeded)
  identity(wrong_role)["possible_exposed_role"] = "region"
  assert not matches(wrong_role)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["supporting"]["page"]["title"] = (
    "Schedule appointment | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_142_uses_progress_navigation_identity_and_workflow_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-142"
  )

  assert configurations["booking-bs-sem-142"] == _normal_configuration(
    "bs-sem-142",
    app="booking-scheduler",
    profile="booking-bs-sem-142",
  )
  assert variant["profile"] == "booking-bs-sem-142"
  assert variant["candidate_type"] == "landmark-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.progress.navigation",
      "mutation_property": "accessibleName",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  expected_text = (
    "Booking progress Service Completed Schedule Current step "
    "Details Not available Review Not available Confirmation Not available"
  )
  assert expected_evidence["selector_hint"] == (
    '[data-testid="booking-progress"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "nav",
    "text": expected_text,
    "accessible_name": "Help & policies",
    "aria_label": "Help & policies",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["landmark_identity_v1"] == {
    "schema_version": "landmark_identity_v1",
    "tag": "nav",
    "possible_exposed_role": "navigation",
    "accessible_name": "Help & policies",
    "label_source": "aria-label",
    "aria_label": "Help & policies",
  }
  scoped = supporting["landmark_scoped_content_v1"]
  assert scoped["label_text"] == "Help & policies"
  assert scoped["contained_content_excerpt"] == (
    f"{expected_text} Booking progress Service"
  )
  assert scoped["contained_headings"] == [
    {
      "kind": "heading",
      "bucket": "headings",
      "tag": "h2",
      "text": "Booking progress",
    }
  ]
  assert scoped["contained_links"] == [
    {
      "kind": "link",
      "bucket": "links",
      "tag": "a",
      "text": "Service",
    }
  ]
  assert scoped["content_counts"] == {"headings": 1, "links": 1}


def test_bs_sem_142_matcher_rejects_identity_workflow_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-142"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "landmark-purpose-mismatch",
    "state_context": {
      "route": "/schedule",
      "url": "http://127.0.0.1:4174/schedule",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["landmark"]["selector"] = (
    "nav:nth-of-type(2)"
  )
  seeded["evidence"]["dom_snippets"] = [
    {
      "selector": "nav:nth-of-type(2)",
      "html": (
        '<nav aria-label="Help &amp; policies" '
        'data-testid="booking-progress"><h2>Booking progress</h2>'
        '<ol><li><a href="/services">Service</a><span>Completed</span></li>'
        '<li aria-current="step">Schedule<span>Current step</span></li>'
        '<li>Details<span>Not available</span></li>'
        '<li>Review<span>Not available</span></li>'
        '<li>Confirmation<span>Not available</span></li></ol></nav>'
      ),
    }
  ]

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["landmark"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def identity(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_identity_v1"]

  def scoped(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_scoped_content_v1"]

  assert matches(seeded)

  clean_name = deepcopy(seeded)
  clean_name["evidence"]["primary"]["landmark"]["accessible_name"] = (
    "Booking progress"
  )
  assert not matches(clean_name)

  wrong_landmark = deepcopy(seeded)
  wrong_landmark["evidence"]["dom_snippets"][0]["html"] = (
    '<nav aria-label="Help &amp; policies" '
    'data-testid="general-navigation">Help &amp; policies</nav>'
  )
  assert not matches(wrong_landmark)

  missing_step = deepcopy(seeded)
  scoped(missing_step)["contained_content_excerpt"] = (
    "Booking progress Service Completed Schedule Current step "
    "Details Not available Review Not available Booking progress Service"
  )
  assert not matches(missing_step)

  wrong_current_step = deepcopy(seeded)
  scoped(wrong_current_step)["contained_content_excerpt"] = (
    "Booking progress Service Current step Schedule Available "
    "Details Not available Review Not available Confirmation Not available "
    "Booking progress Service"
  )
  assert not matches(wrong_current_step)

  wrong_link = deepcopy(seeded)
  scoped(wrong_link)["contained_links"][0]["text"] = "Help & policies"
  assert not matches(wrong_link)

  wrong_role = deepcopy(seeded)
  identity(wrong_role)["possible_exposed_role"] = "region"
  assert not matches(wrong_role)

  wrong_name_source = deepcopy(seeded)
  identity(wrong_name_source)["label_source"] = "title"
  assert not matches(wrong_name_source)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["supporting"]["page"]["title"] = (
    "Help & policies | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/help"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/help"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_143_uses_service_region_identity_and_scoped_controls():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-143"
  )

  assert configurations["booking-bs-sem-143"] == _normal_configuration(
    "bs-sem-143",
    app="booking-scheduler",
    profile="booking-bs-sem-143",
  )
  assert variant["profile"] == "booking-bs-sem-143"
  assert variant["candidate_type"] == "landmark-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S001"],
    "routes": ["/services"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.services.region",
      "mutation_property": "accessibleName",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="service-selection-region"]'
  )
  assert expected_evidence["attributes"]["tag"] == "section"
  assert expected_evidence["attributes"]["accessible_name"] == (
    "Current booking summary"
  )
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["page"]["title"] == (
    "Select service | Booking Scheduler Benchmark"
  )
  assert supporting["landmark_identity_v1"] == {
    "schema_version": "landmark_identity_v1",
    "tag": "section",
    "possible_exposed_role": "region",
    "accessible_name": "Current booking summary",
    "label_source": "aria-label",
    "aria_label": "Current booking summary",
    "aria_labelledby": "",
    "labelledby_text": "",
    "exposure_reason": "named section/region evidence",
  }
  scoped = supporting["landmark_scoped_content_v1"]
  assert scoped["label_text"] == "Current booking summary"
  assert "Appointment location Clinic Harbor Point Clinic" in (
    scoped["contained_content_excerpt"]
  )
  assert scoped["contained_headings"][0]["text"] == "Choose a service"
  assert [item["text"] for item in scoped["contained_controls"]] == [
    "Continue to schedule",
    "Consultation30 minutesInitial planning appointment for the benchmark fixture.",
    "Repair assessment45 minutesAssessment appointment with a longer fixed duration.",
    "Follow-up call15 minutesShort follow-up appointment for contrast in the service list.",
  ]
  assert scoped["contained_links"] == [
    {
      "kind": "link",
      "bucket": "links",
      "tag": "a",
      "text": "Preparation information",
    }
  ]
  assert scoped["content_counts"] == {
    "headings": 2,
    "controls": 4,
    "links": 1,
  }


def test_bs_sem_143_matcher_rejects_summary_and_context_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-143"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "landmark-purpose-mismatch",
    "state_context": {
      "route": "/services",
      "url": "http://127.0.0.1:4174/services",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["landmark"]["selector"] = (
    "section:nth-of-type(1)"
  )
  seeded["evidence"]["dom_snippets"] = [
    {
      "selector": "section:nth-of-type(1)",
      "html": (
        '<section aria-label="Current booking summary" '
        'data-testid="service-selection-region">'
        '<h2 id="service-selection-heading">Choose a service</h2>'
        '<fieldset><legend>Available services</legend>'
        '<input type="radio" name="service"></fieldset>'
        '<button>Continue to schedule</button></section>'
      ),
    }
  ]

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["landmark"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def identity(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_identity_v1"]

  def scoped(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_scoped_content_v1"]

  assert matches(seeded)

  clean_region = deepcopy(seeded)
  clean_region["evidence"]["primary"]["landmark"]["accessible_name"] = (
    "Choose a service"
  )
  assert not matches(clean_region)

  genuine_summary = deepcopy(seeded)
  genuine_summary["evidence"]["primary"]["landmark"].update({
    "tag": "aside",
    "text": (
      "Booking summary Service No service selected Duration Not selected "
      "Date No date selected Time No time selected"
    ),
    "text_sample": (
      "Booking summary Service No service selected Duration Not selected "
      "Date No date selected Time No time selected"
    ),
  })
  identity(genuine_summary)["tag"] = "aside"
  identity(genuine_summary)["possible_exposed_role"] = "complementary"
  genuine_summary["evidence"]["dom_snippets"][0]["html"] = (
    '<aside aria-label="Current booking summary">'
    '<section data-testid="booking-summary"><h2>Booking summary</h2></section>'
    "</aside>"
  )
  assert not matches(genuine_summary)

  wrong_region = deepcopy(seeded)
  wrong_region["evidence"]["dom_snippets"][0]["html"] = (
    '<section aria-label="Current booking summary" '
    'data-testid="unrelated-region">Choose a service</section>'
  )
  assert not matches(wrong_region)

  wrong_name_source = deepcopy(seeded)
  identity(wrong_name_source)["label_source"] = "aria-labelledby"
  assert not matches(wrong_name_source)

  missing_heading = deepcopy(seeded)
  scoped(missing_heading)["contained_headings"][0]["text"] = "Booking summary"
  assert not matches(missing_heading)

  missing_provider = deepcopy(seeded)
  scoped(missing_provider)["contained_content_excerpt"] = scoped(
    missing_provider
  )["contained_content_excerpt"].replace("Harbor Point Clinic", "Unknown clinic")
  assert not matches(missing_provider)

  missing_service = deepcopy(seeded)
  scoped(missing_service)["contained_controls"].pop()
  assert not matches(missing_service)

  unrelated_occurrence = deepcopy(seeded)
  unrelated_occurrence["evidence"]["primary"]["landmark"]["tag"] = "div"
  identity(unrelated_occurrence)["tag"] = "div"
  identity(unrelated_occurrence)["possible_exposed_role"] = ""
  assert not matches(unrelated_occurrence)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/schedule"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/schedule"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_144_uses_review_summary_identity_and_appointment_content():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-144"
  )

  assert configurations["booking-bs-sem-144"] == _normal_configuration(
    "bs-sem-144",
    app="booking-scheduler",
    profile="booking-bs-sem-144",
  )
  assert variant["profile"] == "booking-bs-sem-144"
  assert variant["candidate_type"] == "landmark-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.summaryAside",
      "mutation_property": "accessibleName",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="review-booking-summary-aside"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "aside",
    "text": (
      "Booking summary Service Consultation Duration 30 minutes "
      "Date June 16, 2026 Time 09:00"
    ),
    "accessible_name": "Customer details",
    "aria_label": "Customer details",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["page"]["title"] == (
    "Review appointment | Booking Scheduler Benchmark"
  )
  assert supporting["landmark_identity_v1"] == {
    "schema_version": "landmark_identity_v1",
    "tag": "aside",
    "possible_exposed_role": "complementary",
    "accessible_name": "Customer details",
    "label_source": "aria-label",
    "aria_label": "Customer details",
    "aria_labelledby": "",
    "labelledby_text": "",
    "exposure_reason": "structural landmark evidence",
  }
  scoped = supporting["landmark_scoped_content_v1"]
  assert scoped["label_text"] == "Customer details"
  assert scoped["contained_content_excerpt"] == (
    "Booking summary Service Consultation Duration 30 minutes "
    "Date June 16, 2026 Time 09:00 Booking summary"
  )
  assert scoped["contained_headings"] == [
    {
      "kind": "heading",
      "bucket": "context",
      "text": "Booking summary",
    }
  ]
  assert scoped["contained_controls"] == []
  assert scoped["contained_links"] == []
  assert scoped["content_counts"] == {"headings": 1}
  assert "Change service" in supporting["context"]["nearby_text"]
  assert all(
    action in supporting["context"]["parent_text"]
    for action in (
      "Change service",
      "Change appointment",
      "Edit details",
      "Cancellation policy",
      "Rescheduling help",
    )
  )


def test_bs_sem_144_matcher_rejects_customer_region_and_context_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-144"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "landmark-purpose-mismatch",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["landmark"]["selector"] = (
    "aside:nth-of-type(1)"
  )
  seeded["evidence"]["dom_snippets"] = [
    {
      "selector": "aside:nth-of-type(1)",
      "html": (
        '<aside aria-label="Customer details" '
        'data-testid="review-booking-summary-aside">'
        '<section data-testid="booking-summary" '
        'aria-labelledby="booking-summary-heading">'
        '<h2 id="booking-summary-heading">Booking summary</h2>'
        '<dl><dt>Service</dt><dd>Consultation</dd>'
        '<dt>Duration</dt><dd>30 minutes</dd>'
        '<dt>Date</dt><dd>June 16, 2026</dd>'
        '<dt>Time</dt><dd>09:00</dd></dl></section></aside>'
      ),
    }
  ]

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["landmark"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def identity(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_identity_v1"]

  def scoped(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_scoped_content_v1"]

  assert matches(seeded)

  clean_summary = deepcopy(seeded)
  clean_summary["evidence"]["primary"]["landmark"]["accessible_name"] = (
    "Current booking summary"
  )
  assert not matches(clean_summary)

  genuine_customer = deepcopy(seeded)
  genuine_customer["evidence"]["primary"]["landmark"].update({
    "tag": "section",
    "text": (
      "Customer details Full name Jordan Lee Email "
      "jordan.lee@example.test Phone 555-0134 Edit details"
    ),
    "text_sample": (
      "Customer details Full name Jordan Lee Email "
      "jordan.lee@example.test Phone 555-0134 Edit details"
    ),
    "aria_label": None,
    "aria_labelledby": "review-customer-heading",
  })
  identity(genuine_customer).update({
    "tag": "section",
    "possible_exposed_role": "region",
    "label_source": "aria-labelledby",
    "aria_label": "",
    "aria_labelledby": "review-customer-heading",
    "labelledby_text": "Customer details",
  })
  genuine_customer["evidence"]["dom_snippets"][0]["html"] = (
    '<section aria-labelledby="review-customer-heading" '
    'data-testid="review-customer-summary">'
    '<h3 id="review-customer-heading">Customer details</h3>'
    "<dl><dt>Full name</dt><dd>Jordan Lee</dd></dl></section>"
  )
  assert not matches(genuine_customer)

  wrong_landmark = deepcopy(seeded)
  wrong_landmark["evidence"]["dom_snippets"][0]["html"] = (
    '<aside aria-label="Customer details" '
    'data-testid="unrelated-summary">Booking summary</aside>'
  )
  assert not matches(wrong_landmark)

  wrong_name_source = deepcopy(seeded)
  identity(wrong_name_source)["label_source"] = "aria-labelledby"
  assert not matches(wrong_name_source)

  missing_summary_heading = deepcopy(seeded)
  scoped(missing_summary_heading)["contained_headings"][0]["text"] = (
    "Customer details"
  )
  assert not matches(missing_summary_heading)

  missing_appointment_value = deepcopy(seeded)
  scoped(missing_appointment_value)["contained_content_excerpt"] = scoped(
    missing_appointment_value
  )["contained_content_excerpt"].replace("09:00", "Not selected")
  assert not matches(missing_appointment_value)

  missing_review_action = deepcopy(seeded)
  missing_review_action["evidence"]["supporting"]["context"][
    "parent_text"
  ] = missing_review_action["evidence"]["supporting"]["context"][
    "parent_text"
  ].replace("Edit details", "Unrelated action")
  assert not matches(missing_review_action)

  unrelated_occurrence = deepcopy(seeded)
  unrelated_occurrence["evidence"]["primary"]["landmark"]["tag"] = "div"
  identity(unrelated_occurrence)["tag"] = "div"
  identity(unrelated_occurrence)["possible_exposed_role"] = ""
  assert not matches(unrelated_occurrence)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_145_uses_confirmation_provider_identity_and_scoped_links():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-145"
  )

  assert configurations["booking-bs-sem-145"] == _normal_configuration(
    "bs-sem-145",
    app="booking-scheduler",
    profile="booking-bs-sem-145",
  )
  assert variant["profile"] == "booking-bs-sem-145"
  assert variant["candidate_type"] == "landmark-purpose-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.confirmation.provider",
      "mutation_property": "accessibleName",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == (
    '[data-testid="confirmation-provider-summary"]'
  )
  assert expected_evidence["attributes"] == {
    "tag": "section",
    "text": (
      "Clinic and location Clinic Harbor Point Clinic Location "
      "24 Cedar Lane, Northbridge Directions Contact clinic"
    ),
    "accessible_name": "Customer contact details",
    "aria_label": "Customer contact details",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["page"]["title"] == (
    "Booking confirmed | Booking Scheduler Benchmark"
  )
  assert supporting["landmark_identity_v1"] == {
    "schema_version": "landmark_identity_v1",
    "tag": "section",
    "possible_exposed_role": "region",
    "accessible_name": "Customer contact details",
    "label_source": "aria-label",
    "aria_label": "Customer contact details",
    "aria_labelledby": "",
    "labelledby_text": "",
    "exposure_reason": "named section/region evidence",
  }
  scoped = supporting["landmark_scoped_content_v1"]
  assert scoped["label_text"] == "Customer contact details"
  assert "Harbor Point Clinic" in scoped["contained_content_excerpt"]
  assert "24 Cedar Lane, Northbridge" in scoped["contained_content_excerpt"]
  assert scoped["contained_headings"] == [
    {
      "kind": "heading",
      "bucket": "headings",
      "tag": "h3",
      "text": "Clinic and location",
    }
  ]
  assert scoped["contained_controls"] == []
  assert scoped["contained_links"] == [
    {
      "kind": "link",
      "bucket": "links",
      "tag": "a",
      "text": "Directions",
    },
    {
      "kind": "link",
      "bucket": "links",
      "tag": "a",
      "text": "Contact clinic",
    },
  ]
  assert scoped["content_counts"] == {"headings": 1, "links": 2}
  assert supporting["context"]["section_heading"] == "Clinic and location"
  assert "Contact detailsFull nameJordan Lee" in (
    supporting["context"]["nearby_text"]
  )


def test_bs_sem_145_matcher_rejects_customer_and_clinic_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-145"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "landmark-purpose-mismatch",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4174/confirmation",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["landmark"]["selector"] = (
    "section:nth-of-type(3)"
  )
  seeded["evidence"]["dom_snippets"] = [
    {
      "selector": "section:nth-of-type(3)",
      "html": (
        '<section aria-label="Customer contact details" '
        'data-testid="confirmation-provider-summary">'
        '<h3 id="confirmation-provider-heading">Clinic and location</h3>'
        "<dl><dt>Clinic</dt><dd>Harbor Point Clinic</dd>"
        "<dt>Location</dt><dd>24 Cedar Lane, Northbridge</dd></dl>"
        '<a href="/help#directions">Directions</a>'
        '<a href="/help#contact">Contact clinic</a></section>'
      ),
    }
  ]

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["landmark"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  def identity(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_identity_v1"]

  def scoped(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["landmark_scoped_content_v1"]

  assert matches(seeded)

  clean_region = deepcopy(seeded)
  clean_region["evidence"]["primary"]["landmark"]["accessible_name"] = (
    "Clinic and location"
  )
  assert not matches(clean_region)

  genuine_customer = deepcopy(seeded)
  genuine_customer["evidence"]["primary"]["landmark"].update({
    "text": (
      "Contact details Full name Jordan Lee Email "
      "jordan.lee@example.test Phone 555-0134"
    ),
    "text_sample": (
      "Contact details Full name Jordan Lee Email "
      "jordan.lee@example.test Phone 555-0134"
    ),
    "accessible_name": "Contact details",
    "aria_label": None,
    "aria_labelledby": "confirmed-customer-heading",
  })
  identity(genuine_customer).update({
    "accessible_name": "Contact details",
    "label_source": "aria-labelledby",
    "aria_label": "",
    "aria_labelledby": "confirmed-customer-heading",
    "labelledby_text": "Contact details",
  })
  genuine_customer["evidence"]["dom_snippets"][0]["html"] = (
    '<section aria-labelledby="confirmed-customer-heading">'
    '<h3 id="confirmed-customer-heading">Contact details</h3>'
    "<dl><dt>Full name</dt><dd>Jordan Lee</dd></dl></section>"
  )
  assert not matches(genuine_customer)

  wrong_identity = deepcopy(seeded)
  wrong_identity["evidence"]["dom_snippets"][0]["html"] = (
    '<section aria-label="Customer contact details" '
    'data-testid="unrelated-region">Clinic and location</section>'
  )
  assert not matches(wrong_identity)

  wrong_role = deepcopy(seeded)
  identity(wrong_role)["possible_exposed_role"] = "complementary"
  assert not matches(wrong_role)

  wrong_name_source = deepcopy(seeded)
  identity(wrong_name_source)["label_source"] = "aria-labelledby"
  assert not matches(wrong_name_source)

  missing_provider = deepcopy(seeded)
  scoped(missing_provider)["contained_content_excerpt"] = scoped(
    missing_provider
  )["contained_content_excerpt"].replace(
    "Harbor Point Clinic",
    "Unknown provider",
  )
  assert not matches(missing_provider)

  missing_location = deepcopy(seeded)
  scoped(missing_location)["contained_content_excerpt"] = scoped(
    missing_location
  )["contained_content_excerpt"].replace(
    "24 Cedar Lane, Northbridge",
    "Unknown location",
  )
  assert not matches(missing_location)

  missing_support_link = deepcopy(seeded)
  scoped(missing_support_link)["contained_links"].pop()
  assert not matches(missing_support_link)

  unrelated_contact_text = deepcopy(seeded)
  unrelated_contact_text["evidence"]["primary"]["landmark"].update({
    "text": "Customer contact details Email support@example.test",
    "text_sample": "Customer contact details Email support@example.test",
  })
  assert not matches(unrelated_contact_text)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)


def test_bs_sem_147_uses_exact_details_title_form_and_appointment_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-147"
  )

  assert configurations["booking-bs-sem-147"] == _normal_configuration(
    "bs-sem-147",
    app="booking-scheduler",
    profile="booking-bs-sem-147",
  )
  assert variant["profile"] == "booking-bs-sem-147"
  assert variant["candidate_type"] == "page-title-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [{
    "subject": "booking.page.details",
    "mutation_property": "documentTitle",
  }]
  assert variant["distinct_from"]["variant_id"] == "bs-sem-150"
  assert variant["expected_candidate"] == {
    "candidate_type": "page-title-not-descriptive",
    "selection_reason": "page_title_with_route_and_content_context",
    "type": "page-title-not-descriptive",
    "title": "Help & policies | Booking Scheduler Benchmark",
    "route": "/details",
    "primary_heading": "Booking details",
  }

  expected_evidence = variant["expected_evidence"]
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert expected_evidence["attributes"] == {
    "title": "Help & policies | Booking Scheduler Benchmark"
  }
  assert supporting["route"] == "/details"
  assert [heading["text"] for heading in supporting["headings"]] == [
    "Booking details",
    "Booking progress",
    "Customer details",
    "Booking summary",
  ]
  assert [control["name"] for control in supporting["form_controls"]] == [
    "fullName",
    "email",
    "phone",
  ]
  assert [control["label"] for control in supporting["form_controls"]] == [
    "Full nameRequired",
    "EmailRequired",
    "PhoneRequired",
  ]
  assert supporting["buttons"] == [{
    "tag": "button",
    "type": "submit",
    "text": "Continue to review",
    "accessible_name": "Continue to review",
    "disabled": False,
    "visible": True,
  }]
  assert supporting["landmarks"] == [{
    "tag": "aside",
    "accessible_name": "Current booking summary",
    "aria_label": "Current booking summary",
    "text_sample": (
      "Booking summary Service Consultation Duration 30 minutes Date "
      "June 16, 2026 Time 09:00"
    ),
    "visible": True,
  }]
  assert "Details Current step" in supporting["body_text_sample"]


def test_bs_sem_147_matcher_rejects_help_and_incomplete_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-147"
  )
  expected_evidence = variant["expected_evidence"]
  expected_state = variant["expected_state"]
  seeded = {
    "candidate_type": "page-title-not-descriptive",
    "state_context": {
      "route": "/details",
      "url": "http://127.0.0.1:4174/details",
      "benchmark_state_id": "BS-S003",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["page"]
    return all((
      candidate["candidate_type"] == variant["candidate_type"],
      _element_matches_expected(primary, expected_evidence, record=candidate),
      _candidate_matches_expected_evidence(candidate, expected_evidence),
      _candidate_matches_expected_destination(
        candidate,
        variant["expected_candidate"],
      ),
      _state_matches_expected_constraints(
        has_routes=True,
        route_matches=_candidate_route_matches(
          candidate,
          expected_state["routes"],
        ),
        has_benchmark_state_ids=True,
        benchmark_matches=(
          candidate["state_context"].get("benchmark_state_id")
          in expected_state["benchmark_state_ids"]
        ),
      ),
    ))

  assert matches(seeded)

  clean_details = deepcopy(seeded)
  clean_details["evidence"]["primary"]["page"]["title"] = (
    "Booking details | Booking Scheduler Benchmark"
  )
  assert not matches(clean_details)

  genuine_help = deepcopy(seeded)
  genuine_help["state_context"].update({
    "route": "/help",
    "url": "http://127.0.0.1:4174/help",
    "benchmark_state_id": "",
  })
  genuine_help["evidence"]["supporting"].update({
    "route": "/help",
    "headings": [{"level": 1, "text": "Help & policies"}],
    "buttons": [],
    "form_controls": [],
    "landmarks": [],
  })
  assert not matches(genuine_help)

  wrong_heading = deepcopy(seeded)
  wrong_heading["evidence"]["supporting"]["headings"][0]["text"] = (
    "Help & policies"
  )
  assert not matches(wrong_heading)

  missing_customer_heading = deepcopy(seeded)
  missing_customer_heading["evidence"]["supporting"]["headings"].pop(2)
  assert not matches(missing_customer_heading)

  wrong_control = deepcopy(seeded)
  wrong_control["evidence"]["supporting"]["form_controls"][1]["name"] = (
    "search"
  )
  assert not matches(wrong_control)

  missing_form_control = deepcopy(seeded)
  missing_form_control["evidence"]["supporting"]["form_controls"].pop(1)
  assert not matches(missing_form_control)

  missing_selected_appointment = deepcopy(seeded)
  missing_selected_appointment["evidence"]["supporting"]["landmarks"] = []
  assert not matches(missing_selected_appointment)

  wrong_selected_appointment = deepcopy(seeded)
  wrong_selected_appointment["evidence"]["supporting"]["landmarks"][0][
    "text_sample"
  ] = "Booking summary Service Unknown Date Unknown Time Unknown"
  assert not matches(wrong_selected_appointment)

  missing_continue_action = deepcopy(seeded)
  missing_continue_action["evidence"]["supporting"]["buttons"] = []
  assert not matches(missing_continue_action)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/help"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/help"
  assert not matches(wrong_route)

  wrong_state = deepcopy(seeded)
  wrong_state["state_context"]["benchmark_state_id"] = "BS-S004"
  assert not matches(wrong_state)


def test_bs_sem_148_uses_exact_review_title_and_pending_confirmation_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-148"
  )

  assert configurations["booking-bs-sem-148"] == _normal_configuration(
    "bs-sem-148",
    app="booking-scheduler",
    profile="booking-bs-sem-148",
  )
  assert variant["profile"] == "booking-bs-sem-148"
  assert variant["candidate_type"] == "page-title-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.page.review",
      "mutation_property": "documentTitle",
    }
  ]
  assert variant["distinct_from"]["variant_id"] == "bs-sem-133"
  assert variant["expected_candidate"] == {
    "candidate_type": "page-title-not-descriptive",
    "selection_reason": "page_title_with_route_and_content_context",
    "type": "page-title-not-descriptive",
    "title": "Booking confirmed | Booking Scheduler Benchmark",
    "route": "/review",
    "primary_heading": "Review appointment",
  }

  expected_evidence = variant["expected_evidence"]
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert expected_evidence["attributes"] == {
    "title": "Booking confirmed | Booking Scheduler Benchmark"
  }
  assert supporting["route"] == "/review"
  assert [heading["text"] for heading in supporting["headings"]] == [
    "Review appointment",
    "Booking progress",
    "Review appointment details",
    "Service",
    "Date and time",
    "Customer details",
    "Clinic and location",
    "Booking summary",
  ]
  assert supporting["buttons"] == [{
    "tag": "button",
    "type": "button",
    "text": "Confirm booking",
    "accessible_name": "Confirm booking",
    "disabled": False,
    "visible": True,
  }]
  assert "No appointment has been confirmed yet." in (
    supporting["body_text_sample"]
  )
  assert "Consultation" in supporting["body_text_sample"]
  assert "June 16, 2026" in supporting["body_text_sample"]


def test_bs_sem_148_matcher_rejects_confirmed_and_incomplete_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-148"
  )
  expected_evidence = variant["expected_evidence"]
  expected_state = variant["expected_state"]
  seeded = {
    "candidate_type": "page-title-not-descriptive",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
      "benchmark_state_id": "BS-S004",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict) -> bool:
    routes = expected_state["routes"]
    benchmark_states = expected_state["benchmark_state_ids"]
    route_matches = _candidate_route_matches(candidate, routes)
    benchmark_matches = (
      candidate["state_context"].get("benchmark_state_id")
      in benchmark_states
    )
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=benchmark_matches,
        ),
      )
    )

  assert matches(seeded)

  clean_review = deepcopy(seeded)
  clean_review["evidence"]["primary"]["page"]["title"] = (
    "Review appointment | Booking Scheduler Benchmark"
  )
  assert not matches(clean_review)

  genuine_confirmation = deepcopy(seeded)
  genuine_confirmation["state_context"].update({
    "route": "/confirmation",
    "url": "http://127.0.0.1:4174/confirmation",
    "benchmark_state_id": "",
  })
  genuine_confirmation["evidence"]["supporting"].update({
    "route": "/confirmation",
    "headings": [{"level": 1, "text": "Booking confirmed"}],
    "buttons": [],
    "body_text_sample": (
      "Booking confirmed Your appointment is confirmed Confirmation reference"
    ),
  })
  assert not matches(genuine_confirmation)

  wrong_h1 = deepcopy(seeded)
  wrong_h1["evidence"]["supporting"]["headings"][0]["text"] = (
    "Booking confirmed"
  )
  assert not matches(wrong_h1)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = (
    "http://127.0.0.1:4174/confirmation"
  )
  assert not matches(wrong_route)

  missing_pending_context = deepcopy(seeded)
  missing_pending_context["evidence"]["supporting"]["body_text_sample"] = (
    "Review appointment Appointment details Customer details"
  )
  assert not matches(missing_pending_context)

  missing_confirmation_action = deepcopy(seeded)
  missing_confirmation_action["evidence"]["supporting"]["buttons"] = []
  assert not matches(missing_confirmation_action)

  wrong_state = deepcopy(seeded)
  wrong_state["state_context"]["benchmark_state_id"] = "BS-S003"
  assert not matches(wrong_state)

  incomplete_content = deepcopy(seeded)
  incomplete_content["evidence"]["supporting"]["headings"].pop(5)
  assert not matches(incomplete_content)


def test_bs_sem_149_uses_exact_confirmation_title_and_completed_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-149"
  )

  assert configurations["booking-bs-sem-149"] == _normal_configuration(
    "bs-sem-149",
    app="booking-scheduler",
    profile="booking-bs-sem-149",
  )
  assert variant["profile"] == "booking-bs-sem-149"
  assert variant["candidate_type"] == "page-title-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/confirmation"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.page.confirmation",
      "mutation_property": "documentTitle",
    }
  ]
  assert variant["distinct_from"]["variant_id"] == "bs-sem-148"
  assert variant["expected_candidate"] == {
    "candidate_type": "page-title-not-descriptive",
    "selection_reason": "page_title_with_route_and_content_context",
    "type": "page-title-not-descriptive",
    "title": "Confirm booking | Booking Scheduler Benchmark",
    "route": "/confirmation",
    "primary_heading": "Booking confirmed",
  }

  expected_evidence = variant["expected_evidence"]
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert expected_evidence["attributes"] == {
    "title": "Confirm booking | Booking Scheduler Benchmark"
  }
  assert supporting["route"] == "/confirmation"
  assert [heading["text"] for heading in supporting["headings"]] == [
    "Booking confirmed",
    "Booking progress",
    "Your appointment is confirmed",
    "Confirmed booking",
    "Contact details",
    "Clinic and location",
  ]
  assert supporting["buttons"] == [{
    "tag": "button",
    "type": "button",
    "text": "Book another appointment",
    "accessible_name": "Book another appointment",
    "disabled": False,
    "visible": True,
  }]
  assert "Your booking is complete." in supporting["body_text_sample"]
  assert "BKG-20260616-0900-CONSULTATION" in supporting["body_text_sample"]
  assert "Confirmation Current step" in supporting["body_text_sample"]


def test_bs_sem_149_matcher_rejects_pending_and_incomplete_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-149"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "page-title-not-descriptive",
    "state_context": {
      "route": "/confirmation",
      "url": "http://127.0.0.1:4174/confirmation",
      "benchmark_state_id": "",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean_confirmation = deepcopy(seeded)
  clean_confirmation["evidence"]["primary"]["page"]["title"] = (
    "Booking confirmed | Booking Scheduler Benchmark"
  )
  assert not matches(clean_confirmation)

  genuine_review = deepcopy(seeded)
  genuine_review["state_context"].update({
    "route": "/review",
    "url": "http://127.0.0.1:4174/review",
    "benchmark_state_id": "BS-S004",
  })
  genuine_review["evidence"]["supporting"].update({
    "route": "/review",
    "headings": [
      {"level": 1, "text": "Review appointment"},
      {"level": 2, "text": "Review appointment details"},
    ],
    "buttons": [{
      "tag": "button",
      "type": "button",
      "text": "Confirm booking",
      "accessible_name": "Confirm booking",
      "disabled": False,
      "visible": True,
    }],
    "body_text_sample": (
      "Review appointment Review only. No appointment has been confirmed yet. "
      "Confirm booking"
    ),
  })
  assert not matches(genuine_review)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/review"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/review"
  assert not matches(wrong_route)

  wrong_heading = deepcopy(seeded)
  wrong_heading["evidence"]["supporting"]["headings"][0]["text"] = (
    "Review appointment"
  )
  assert not matches(wrong_heading)

  missing_confirmation_message = deepcopy(seeded)
  missing_confirmation_message["evidence"]["supporting"][
    "body_text_sample"
  ] = "Booking confirmed Confirmed booking Reference BKG-20260616-0900-CONSULTATION"
  assert not matches(missing_confirmation_message)

  missing_reference = deepcopy(seeded)
  missing_reference["evidence"]["supporting"]["body_text_sample"] = (
    "Booking confirmed Your appointment is confirmed Your booking is complete."
  )
  assert not matches(missing_reference)

  missing_completed_context = deepcopy(seeded)
  missing_completed_context["evidence"]["supporting"]["body_text_sample"] = (
    "Confirm booking appears in unrelated content."
  )
  assert not matches(missing_completed_context)

  missing_next_action = deepcopy(seeded)
  missing_next_action["evidence"]["supporting"]["buttons"] = []
  assert not matches(missing_next_action)

  incomplete_evidence = deepcopy(seeded)
  incomplete_evidence["evidence"]["supporting"].pop("body_text_sample")
  assert not matches(incomplete_evidence)


def test_bs_sem_150_uses_exact_help_page_title_and_structured_context():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-150"
  )

  assert configurations["booking-bs-sem-150"] == _normal_configuration(
    "bs-sem-150",
    app="booking-scheduler",
    profile="booking-bs-sem-150",
  )
  assert variant["profile"] == "booking-bs-sem-150"
  assert variant["candidate_type"] == "page-title-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.page.help",
      "mutation_property": "documentTitle",
    }
  ]
  assert variant["expected_candidate"] == {
    "candidate_type": "page-title-not-descriptive",
    "selection_reason": "page_title_with_route_and_content_context",
    "type": "page-title-not-descriptive",
    "title": "Schedule appointment | Booking Scheduler Benchmark",
    "route": "/help",
    "primary_heading": "Help & policies",
  }

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["attributes"] == {
    "title": "Schedule appointment | Booking Scheduler Benchmark"
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["route"] == "/help"
  assert [heading["text"] for heading in supporting["headings"]] == [
    "Help & policies",
    "Clinic information",
    "Cancellation policy",
    "Rescheduling",
    "Preparing for your appointment",
    "Contact",
    "Directions",
  ]
  assert "Harbor Point Clinic" in supporting["body_text_sample"]
  assert "24 Cedar Lane, Northbridge" in supporting["body_text_sample"]
  assert "Late cancellations may require a new booking." in (
    supporting["body_text_sample"]
  )


def test_bs_sem_150_matcher_rejects_help_and_schedule_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-150"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "page-title-not-descriptive",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4174/help",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["page"]
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=_candidate_route_matches(candidate, expected_routes),
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  assert matches(seeded)

  clean_help = deepcopy(seeded)
  clean_help["evidence"]["primary"]["page"]["title"] = (
    "Help & policies | Booking Scheduler Benchmark"
  )
  assert not matches(clean_help)

  legitimate_schedule = deepcopy(seeded)
  legitimate_schedule["state_context"].update({
    "route": "/schedule",
    "url": "http://127.0.0.1:4174/schedule",
  })
  legitimate_schedule["evidence"]["supporting"]["route"] = "/schedule"
  legitimate_schedule["evidence"]["supporting"]["headings"][0]["text"] = (
    "Schedule appointment"
  )
  legitimate_schedule["evidence"]["supporting"]["body_text_sample"] = (
    "Schedule appointment Choose a supported fixture date and one available "
    "appointment time. Booking progress Available times"
  )
  assert not matches(legitimate_schedule)

  wrong_h1 = deepcopy(seeded)
  wrong_h1["evidence"]["supporting"]["headings"][0]["text"] = (
    "Schedule appointment"
  )
  assert not matches(wrong_h1)

  missing_help_content = deepcopy(seeded)
  del missing_help_content["evidence"]["supporting"]["headings"][2]
  assert not matches(missing_help_content)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/services"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/services"
  assert not matches(wrong_route)

  unrelated_scheduling_text = deepcopy(seeded)
  unrelated_scheduling_text["evidence"]["supporting"]["body_text_sample"] = (
    "Schedule appointment appears in unrelated navigation text."
  )
  assert not matches(unrelated_scheduling_text)

  missing_essential_context = deepcopy(seeded)
  missing_essential_context["evidence"]["supporting"].pop("body_text_sample")
  assert not matches(missing_essential_context)


def test_bs_sem_118_uses_service_heading_and_scoped_panel_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-118"] == _normal_configuration(
    "bs-sem-118",
    app="booking-scheduler",
    profile="booking-bs-sem-118",
  )

  variant = variants["bs-sem-118"]
  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-118"
  assert variant["candidate_type"] == "heading-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "text",
      "subject": "booking.review.serviceHeading",
    }
  ]
  assert expected_evidence["selector_hint"] == "h3#review-service-heading"
  assert expected_evidence["attributes"] == {
    "tag": "h3",
    "text": "Date and time",
    "level": 3,
    "accessible_name": "Date and time",
  }
  assert candidate_evidence["primary"]["heading"] == {
    "tag": "h3",
    "selector": "h3#review-service-heading",
    "text": "Date and time",
    "level": 3,
    "accessible_name": "Date and time",
  }
  assert candidate_evidence["supporting"]["context"] == {
    "nearby_text": "NameConsultationDuration30 minutes",
    "parent_text": (
      "Date and timeNameConsultationDuration30 minutesChange service"
    ),
    "section_heading": "Date and time",
  }
  assert candidate_evidence["supporting"]["heading_scoped_content"] == {
    "schema_version": "heading_scoped_content_v1",
    "source": "labelledby_landmark_text_sample",
    "source_element_ref": {
      "bucket": "landmarks",
      "tag": "section",
    },
    "text_excerpt": (
      "Date and time Name Consultation Duration 30 minutes Change service"
    ),
    "truncated": False,
  }


def test_bs_sem_131_uses_services_heading_and_structured_page_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-131"
  )

  assert configurations["booking-bs-sem-131"] == _normal_configuration(
    "bs-sem-131",
    app="booking-scheduler",
    profile="booking-bs-sem-131",
  )
  assert variant["profile"] == "booking-bs-sem-131"
  assert variant["candidate_type"] == "heading-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S001"],
    "routes": ["/services"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.page.services",
      "mutation_property": "text",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  candidate_evidence = expected_evidence["candidate_evidence"]
  assert expected_evidence["selector_hint"] == "h1:nth-of-type(1)"
  assert expected_evidence["attributes"] == {
    "tag": "h1",
    "text": "Enter customer details",
    "level": 1,
    "accessible_name": "Enter customer details",
  }
  assert candidate_evidence["primary"]["heading"] == {
    "tag": "h1",
    "selector": "h1:nth-of-type(1)",
    "text": "Enter customer details",
    "level": 1,
    "accessible_name": "Enter customer details",
  }
  supporting = candidate_evidence["supporting"]
  assert supporting["page"] == {
    "title": "Select service | Booking Scheduler Benchmark",
  }
  assert supporting["heading_outline"]["window"] == [
    {
      "position": "current",
      "level": 1,
      "tag": "h1",
      "text": "Enter customer details",
      "accessible_name": "Enter customer details",
    },
    {
      "position": "next",
      "level": 2,
      "tag": "h2",
      "text": "Booking progress",
      "accessible_name": "Booking progress",
    },
  ]
  heading_scope = supporting["heading_scope"]
  assert set(heading_scope) == {
    "schema_version",
    "strategy",
    "content_counts",
    "sampled_items",
  }
  assert heading_scope["content_counts"] == {
    "buttons": 1,
    "form_controls": 3,
    "labels": 3,
    "legends": 1,
  }
  assert {item["text"] for item in heading_scope["sampled_items"]} == {
    "Choose one deterministic service fixture before scheduling.",
    "Service Current step",
    "Schedule Not available",
    "Details Not available",
    "Review Not available",
    "Confirmation Not available",
    "Select one deterministic fixture service before scheduling.",
  }


def test_bs_sem_131_matcher_rejects_heading_purpose_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-131"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "heading-not-descriptive",
    "state_context": {
      "route": "/services",
      "url": "http://127.0.0.1:4174/services",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(
    candidate: dict,
    *,
    canonical_state_matches: bool = True,
  ) -> bool:
    primary = candidate["evidence"]["primary"]["heading"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  assert matches(seeded)

  clean_heading = deepcopy(seeded)
  clean_primary = clean_heading["evidence"]["primary"]["heading"]
  clean_primary["text"] = "Select service"
  clean_primary["accessible_name"] = "Select service"
  assert not matches(clean_heading)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["supporting"]["page"]["title"] = (
    "Booking details | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  missing_scope = deepcopy(seeded)
  del missing_scope["evidence"]["supporting"]["heading_scope"]
  assert not matches(missing_scope)

  details_current = deepcopy(seeded)
  sampled_items = details_current["evidence"]["supporting"][
    "heading_scope"
  ]["sampled_items"]
  sampled_items[1]["text"] = "Service Completed"
  sampled_items[3]["text"] = "Details Current step"
  assert not matches(details_current)

  customer_form = deepcopy(seeded)
  customer_form["evidence"]["supporting"]["heading_scope"][
    "content_counts"
  ]["form_controls"] = 5
  assert not matches(customer_form)

  missing_service_controls = deepcopy(seeded)
  missing_service_controls["evidence"]["supporting"]["heading_scope"][
    "content_counts"
  ]["legends"] = 0
  assert not matches(missing_service_controls)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["heading"]["selector"] = (
    "h2#service-selection-heading"
  )
  assert not matches(wrong_target)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_132_uses_slot_heading_and_related_booking_summary_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-132"
  )

  assert configurations["booking-bs-sem-132"] == _normal_configuration(
    "bs-sem-132",
    app="booking-scheduler",
    profile="booking-bs-sem-132",
  )
  assert variant["profile"] == "booking-bs-sem-132"
  assert variant["candidate_type"] == "heading-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S002"],
    "routes": ["/schedule"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.schedule.slotList",
      "mutation_property": "text",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == "h2#slot-list-heading"
  assert expected_evidence["attributes"] == {
    "tag": "h2",
    "text": "Available times for June 18, 2026",
    "level": 2,
    "accessible_name": "Available times for June 18, 2026",
  }
  candidate_evidence = expected_evidence["candidate_evidence"]
  assert candidate_evidence["primary"]["heading"] == {
    "tag": "h2",
    "selector": "h2#slot-list-heading",
    "text": "Available times for June 18, 2026",
    "level": 2,
    "accessible_name": "Available times for June 18, 2026",
  }
  related = candidate_evidence["supporting"]["related_heading_context"]
  assert related["schema_version"] == "related_heading_context_v1"
  assert related["items"] == [
    {
      "relation": "next_in_outline",
      "heading": {
        "tag": "h2",
        "selector": "h2#booking-summary-heading",
        "text": "Booking summary",
        "level": 2,
        "accessible_name": "Booking summary",
      },
      "scoped_content": {
        "schema_version": "heading_scoped_content_v1",
        "source": "labelledby_landmark_text_sample",
        "source_element_ref": {
          "bucket": "landmarks",
          "selector": "section:nth-of-type(1)",
          "tag": "section",
        },
        "text_excerpt": (
          "Booking summary Service Consultation Duration 30 minutes "
          "Date June 16, 2026 Time No time selected"
        ),
        "truncated": False,
      },
    }
  ]


def test_bs_sem_132_matcher_rejects_date_context_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-132"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "heading-not-descriptive",
    "state_context": {
      "route": "/schedule",
      "url": "http://127.0.0.1:4174/schedule",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(
    candidate: dict,
    *,
    canonical_state_matches: bool = True,
  ) -> bool:
    primary = candidate["evidence"]["primary"]["heading"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def related_item(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"][
      "related_heading_context"
    ]["items"][0]

  assert matches(seeded)

  clean_heading = deepcopy(seeded)
  clean_primary = clean_heading["evidence"]["primary"]["heading"]
  clean_primary["text"] = "Available times for June 16, 2026"
  clean_primary["accessible_name"] = "Available times for June 16, 2026"
  assert not matches(clean_heading)

  matching_summary = deepcopy(seeded)
  related_item(matching_summary)["scoped_content"]["text_excerpt"] = (
    "Booking summary Service Consultation Duration 30 minutes "
    "Date June 18, 2026 Time No time selected"
  )
  assert not matches(matching_summary)

  missing_context = deepcopy(seeded)
  del missing_context["evidence"]["supporting"]["related_heading_context"]
  assert not matches(missing_context)

  missing_date = deepcopy(seeded)
  related_item(missing_date)["scoped_content"]["text_excerpt"] = (
    "Booking summary Service Consultation Duration 30 minutes "
    "Time No time selected"
  )
  assert not matches(missing_date)

  wrong_date = deepcopy(seeded)
  related_item(wrong_date)["scoped_content"]["text_excerpt"] = (
    "Booking summary Service Consultation Duration 30 minutes "
    "Date June 17, 2026 Time No time selected"
  )
  assert not matches(wrong_date)

  wrong_heading = deepcopy(seeded)
  related_item(wrong_heading)["heading"]["text"] = "Choose a time"
  assert not matches(wrong_heading)

  wrong_relation = deepcopy(seeded)
  related_item(wrong_relation)["relation"] = "previous_in_outline"
  assert not matches(wrong_relation)

  unrelated_date = deepcopy(missing_date)
  unrelated_date["evidence"]["supporting"]["body_text"] = (
    "Selected date June 16, 2026"
  )
  assert not matches(unrelated_date)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["heading"]["selector"] = (
    "h2#booking-summary-heading"
  )
  assert not matches(wrong_target)

  wrong_level = deepcopy(seeded)
  wrong_level["evidence"]["primary"]["heading"]["level"] = 3
  assert not matches(wrong_level)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/details"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/details"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_133_uses_review_heading_and_unconfirmed_scope_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-133"
  )

  assert configurations["booking-bs-sem-133"] == _normal_configuration(
    "bs-sem-133",
    app="booking-scheduler",
    profile="booking-bs-sem-133",
  )
  assert variant["profile"] == "booking-bs-sem-133"
  assert variant["candidate_type"] == "heading-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S004"],
    "routes": ["/review"],
  }
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.review.heading",
      "mutation_property": "text",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["selector_hint"] == "h2#review-heading"
  assert expected_evidence["attributes"] == {
    "tag": "h2",
    "text": "Your appointment is confirmed",
    "level": 2,
    "accessible_name": "Your appointment is confirmed",
  }
  candidate_evidence = expected_evidence["candidate_evidence"]
  assert candidate_evidence["primary"]["heading"] == {
    "tag": "h2",
    "selector": "h2#review-heading",
    "text": "Your appointment is confirmed",
    "level": 2,
    "accessible_name": "Your appointment is confirmed",
  }
  supporting = candidate_evidence["supporting"]
  assert supporting["page"] == {
    "title": "Review appointment | Booking Scheduler Benchmark",
  }
  assert supporting["heading_scope"] == {
    "schema_version": "heading_scope_v1",
    "strategy": "within_nearest_scope_root_until_next_same_or_higher_heading",
    "content_counts": {
      "paragraphs": 1,
      "buttons": 1,
      "form_controls": 0,
    },
    "sampled_items": [
      {
        "kind": "paragraph",
        "tag": "p",
        "text": "Review only. No appointment has been confirmed yet.",
      }
    ],
  }


def test_bs_sem_133_matcher_rejects_confirmation_and_state_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-133"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "heading-not-descriptive",
    "state_context": {
      "route": "/review",
      "url": "http://127.0.0.1:4174/review",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(
    candidate: dict,
    *,
    canonical_state_matches: bool = True,
  ) -> bool:
    primary = candidate["evidence"]["primary"]["heading"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def scope(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["heading_scope"]

  assert matches(seeded)

  clean_heading = deepcopy(seeded)
  clean_primary = clean_heading["evidence"]["primary"]["heading"]
  clean_primary["text"] = "Review appointment details"
  clean_primary["accessible_name"] = "Review appointment details"
  assert not matches(clean_heading)

  missing_scope = deepcopy(seeded)
  del missing_scope["evidence"]["supporting"]["heading_scope"]
  assert not matches(missing_scope)

  missing_notice = deepcopy(seeded)
  scope(missing_notice)["sampled_items"] = []
  assert not matches(missing_notice)

  confirmed_notice = deepcopy(seeded)
  scope(confirmed_notice)["sampled_items"][0]["text"] = (
    "Your appointment has been confirmed."
  )
  assert not matches(confirmed_notice)

  unrelated_notice = deepcopy(missing_notice)
  unrelated_notice["evidence"]["supporting"]["body_text"] = (
    "Review only. No appointment has been confirmed yet."
  )
  assert not matches(unrelated_notice)

  missing_action = deepcopy(seeded)
  scope(missing_action)["content_counts"]["buttons"] = 0
  assert not matches(missing_action)

  customer_form = deepcopy(seeded)
  scope(customer_form)["content_counts"]["form_controls"] = 4
  assert not matches(customer_form)

  wrong_outline = deepcopy(seeded)
  wrong_outline["evidence"]["supporting"]["heading_outline"]["window"][0][
    "text"
  ] = "Booking summary"
  assert not matches(wrong_outline)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["supporting"]["page"]["title"] = (
    "Booking confirmed | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_target = deepcopy(seeded)
  wrong_target["evidence"]["primary"]["heading"]["selector"] = (
    "h2#booking-summary-heading"
  )
  assert not matches(wrong_target)

  wrong_level = deepcopy(seeded)
  wrong_level["evidence"]["primary"]["heading"]["level"] = 1
  assert not matches(wrong_level)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/confirmation"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_bs_sem_134_uses_directions_heading_and_scoped_location_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-134"
  )

  assert configurations["booking-bs-sem-134"] == _normal_configuration(
    "bs-sem-134",
    app="booking-scheduler",
    profile="booking-bs-sem-134",
  )
  assert variant["profile"] == "booking-bs-sem-134"
  assert variant["candidate_type"] == "heading-not-descriptive"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {"routes": ["/help"]}
  assert variant["mutation_targets"] == [
    {
      "subject": "booking.help.directionsHeading",
      "mutation_property": "text",
    }
  ]

  expected_evidence = variant["expected_evidence"]
  assert expected_evidence["attributes"] == {
    "tag": "h2",
    "text": "Email and phone",
    "level": 2,
    "accessible_name": "Email and phone",
  }
  supporting = expected_evidence["candidate_evidence"]["supporting"]
  assert supporting["structure"] == {
    "parent_tag": "section",
    "nearest_landmark": {
      "tag": "section",
      "selector": "section#directions",
    },
  }
  assert supporting["heading_outline"]["window"] == [
    {
      "position": "previous",
      "level": 2,
      "tag": "h2",
      "text": "Contact",
      "accessible_name": "Contact",
    },
    {
      "position": "current",
      "level": 2,
      "tag": "h2",
      "text": "Email and phone",
      "accessible_name": "Email and phone",
    },
  ]
  assert supporting["heading_scope"]["sampled_items"] == [
    {
      "kind": "paragraph",
      "tag": "p",
      "text": "Harbor Point Clinic 24 Cedar Lane, Northbridge",
    },
    {
      "kind": "paragraph",
      "tag": "p",
      "text": (
        "Use the Cedar Lane entrance and check in at reception on the ground "
        "floor."
      ),
    },
  ]


def test_bs_sem_134_matcher_rejects_scope_identity_and_route_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "bs-sem-134"
  )
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "heading-not-descriptive",
    "state_context": {
      "route": "/help",
      "url": "http://127.0.0.1:4174/help",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }

  def matches(candidate: dict) -> bool:
    primary = candidate["evidence"]["primary"]["heading"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(
          candidate,
          variant["expected_candidate"],
        ),
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=False,
          benchmark_matches=False,
        ),
      )
    )

  def scope(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"]["heading_scope"]

  assert matches(seeded)

  clean_heading = deepcopy(seeded)
  clean_primary = clean_heading["evidence"]["primary"]["heading"]
  clean_primary["text"] = "Directions"
  clean_primary["accessible_name"] = "Directions"
  assert not matches(clean_heading)

  missing_scope = deepcopy(seeded)
  del missing_scope["evidence"]["supporting"]["heading_scope"]
  assert not matches(missing_scope)

  missing_location = deepcopy(seeded)
  scope(missing_location)["sampled_items"] = scope(missing_location)[
    "sampled_items"
  ][1:]
  assert not matches(missing_location)

  missing_arrival = deepcopy(seeded)
  scope(missing_arrival)["sampled_items"] = scope(missing_arrival)[
    "sampled_items"
  ][:1]
  assert not matches(missing_arrival)

  contact_content = deepcopy(seeded)
  contact_content["evidence"]["supporting"]["structure"]["nearest_landmark"][
    "selector"
  ] = "section#contact"
  scope(contact_content)["sampled_items"] = [
    {
      "kind": "definition",
      "tag": "dd",
      "text": "appointments@harborpoint.example",
    },
    {
      "kind": "definition",
      "tag": "dd",
      "text": "555-0168",
    },
  ]
  assert not matches(contact_content)

  wrong_sibling = deepcopy(seeded)
  wrong_sibling["evidence"]["supporting"]["heading_outline"]["window"][0][
    "text"
  ] = "Preparing for your appointment"
  assert not matches(wrong_sibling)

  wrong_title = deepcopy(seeded)
  wrong_title["evidence"]["supporting"]["page"]["title"] = (
    "Contact | Booking Scheduler Benchmark"
  )
  assert not matches(wrong_title)

  wrong_level = deepcopy(seeded)
  wrong_level["evidence"]["primary"]["heading"]["level"] = 3
  assert not matches(wrong_level)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/confirmation"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4174/confirmation"
  assert not matches(wrong_route)


def test_bs_sem_119_uses_phone_control_and_associated_error_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-119"] == _normal_configuration(
    "bs-sem-119",
    app="booking-scheduler",
    profile="booking-bs-sem-119",
  )

  variant = variants["bs-sem-119"]
  expected_evidence = variant["expected_evidence"]
  control_evidence, error_evidence = expected_evidence["all_of"]
  assert "candidate_evidence" not in expected_evidence
  candidate_evidence = error_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-119"
  assert variant["candidate_type"] == "error-message-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "validationMessage",
      "subject": "booking.details.phone",
    }
  ]
  assert control_evidence["primary_evidence_key"] == "form_control"
  assert control_evidence["control"] == {
    "id": "details-phone",
    "name": "phone",
  }
  assert control_evidence["attributes"]["type"] == "tel"
  assert control_evidence["attributes"]["autocomplete"] == "tel"
  assert control_evidence["attributes"]["required"] is True
  assert control_evidence["attributes"]["has_value"] is False
  assert control_evidence["attributes"]["native_validity"]["value_missing"] is True
  assert control_evidence["attribute_contains"] == {
    "label": "Phone",
    "accessible_name": "Phone",
  }
  assert error_evidence == {
    "bucket": "referenced_elements",
    "selector_hint": "p#details-phone-error",
    "attributes": {
      "text": "Choose a date and available time before entering booking details."
    },
    "primary_evidence_key": "error_message",
    "candidate_evidence": candidate_evidence,
  }
  assert candidate_evidence["primary"]["error_message"] == {
    "selector": "p#details-phone-error",
    "text": "Choose a date and available time before entering booking details.",
    "relationship_type": "describes",
    "method": "aria-describedby",
  }
  assert candidate_evidence["supporting"]["error_message_context_v1"][
    "control"
  ]["value_state"] == "empty"


def test_bs_sem_138_uses_full_name_control_and_associated_error_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-138"] == _normal_configuration(
    "bs-sem-138",
    app="booking-scheduler",
    profile="booking-bs-sem-138",
  )

  variant = variants["bs-sem-138"]
  expected_evidence = variant["expected_evidence"]
  control_evidence, error_evidence = expected_evidence["all_of"]
  assert "candidate_evidence" not in expected_evidence
  candidate_evidence = error_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-138"
  assert variant["candidate_type"] == "error-message-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "validationMessage",
      "subject": "booking.details.fullName",
    }
  ]
  assert control_evidence["primary_evidence_key"] == "form_control"
  assert control_evidence["control"] == {
    "id": "details-fullName",
    "name": "fullName",
  }
  assert control_evidence["attributes"]["type"] == "text"
  assert control_evidence["attributes"]["autocomplete"] == "name"
  assert control_evidence["attributes"]["required"] is True
  assert control_evidence["attributes"]["has_value"] is False
  assert control_evidence["attributes"]["native_validity"][
    "value_missing"
  ] is True
  assert control_evidence["attribute_contains"] == {
    "label": "Full name",
    "accessible_name": "Full name",
  }
  assert error_evidence == {
    "bucket": "referenced_elements",
    "selector_hint": "p#details-fullName-error",
    "attributes": {"text": "Email is required."},
    "primary_evidence_key": "error_message",
    "candidate_evidence": candidate_evidence,
  }
  assert candidate_evidence["primary"]["error_message"] == {
    "selector": "p#details-fullName-error",
    "text": "Email is required.",
    "relationship_type": "describes",
    "method": "aria-describedby",
  }
  assert candidate_evidence["supporting"]["error_message_context_v1"][
    "control"
  ]["value_state"] == "empty"


def test_bs_sem_139_uses_empty_email_missing_value_and_associated_format_error_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-139"] == _normal_configuration(
    "bs-sem-139",
    app="booking-scheduler",
    profile="booking-bs-sem-139",
  )

  variant = variants["bs-sem-139"]
  expected_evidence = variant["expected_evidence"]
  control_evidence, error_evidence = expected_evidence["all_of"]
  assert "candidate_evidence" not in expected_evidence
  candidate_evidence = error_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-139"
  assert variant["candidate_type"] == "error-message-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "validationMessage",
      "subject": "booking.details.email",
    }
  ]
  assert control_evidence["primary_evidence_key"] == "form_control"
  assert control_evidence["control"] == {
    "id": "details-email",
    "name": "email",
  }
  assert control_evidence["attributes"]["type"] == "email"
  assert control_evidence["attributes"]["autocomplete"] == "email"
  assert control_evidence["attributes"]["required"] is True
  assert control_evidence["attributes"]["has_value"] is False
  assert control_evidence["attributes"]["native_validity"] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
    "pattern_mismatch": False,
    "too_long": False,
    "too_short": False,
    "range_underflow": False,
    "range_overflow": False,
    "step_mismatch": False,
    "bad_input": False,
    "custom_error": False,
  }
  assert control_evidence["attribute_contains"] == {
    "label": "Email",
    "accessible_name": "Email",
  }
  assert error_evidence == {
    "bucket": "referenced_elements",
    "selector_hint": "p#details-email-error",
    "attributes": {"text": "Email format is invalid."},
    "primary_evidence_key": "error_message",
    "candidate_evidence": candidate_evidence,
  }
  assert candidate_evidence["primary"]["form_control"][
    "native_validity"
  ] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
  }
  assert candidate_evidence["primary"]["error_message"] == {
    "selector": "p#details-email-error",
    "text": "Email format is invalid.",
    "relationship_type": "describes",
    "method": "aria-describedby",
  }
  error_context = candidate_evidence["supporting"][
    "error_message_context_v1"
  ]
  assert error_context["control"]["selector"] == "input#details-email"
  assert error_context["control"]["value_state"] == "empty"
  assert error_context["control"]["native_validity"] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
  }


def test_bs_sem_140_uses_required_phone_and_associated_optional_error_evidence():
  registry = load_benchmark_registry(REGISTRY)
  configurations = {
    configuration["configuration_id"]: configuration
    for configuration in registry["seeded_configurations"]
  }
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }

  assert configurations["booking-bs-sem-140"] == _normal_configuration(
    "bs-sem-140",
    app="booking-scheduler",
    profile="booking-bs-sem-140",
  )

  variant = variants["bs-sem-140"]
  expected_evidence = variant["expected_evidence"]
  control_evidence, error_evidence = expected_evidence["all_of"]
  assert "candidate_evidence" not in expected_evidence
  candidate_evidence = error_evidence["candidate_evidence"]

  assert variant["profile"] == "booking-bs-sem-140"
  assert variant["candidate_type"] == "error-message-mismatch"
  assert variant["graph_context_needed"] == "not_required"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["BS-S003"],
    "routes": ["/details"],
  }
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "validationMessage",
      "subject": "booking.details.phone",
    }
  ]
  assert control_evidence["primary_evidence_key"] == "form_control"
  assert control_evidence["control"] == {
    "id": "details-phone",
    "name": "phone",
  }
  assert control_evidence["attributes"]["type"] == "tel"
  assert control_evidence["attributes"]["autocomplete"] == "tel"
  assert control_evidence["attributes"]["required"] is True
  assert control_evidence["attributes"]["has_value"] is False
  assert control_evidence["attributes"]["native_validity"] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
    "pattern_mismatch": False,
    "too_long": False,
    "too_short": False,
    "range_underflow": False,
    "range_overflow": False,
    "step_mismatch": False,
    "bad_input": False,
    "custom_error": False,
  }
  assert control_evidence["attribute_contains"] == {
    "label": "Phone",
    "accessible_name": "Phone",
  }
  assert error_evidence == {
    "bucket": "referenced_elements",
    "selector_hint": "p#details-phone-error",
    "attributes": {"text": "Phone is optional."},
    "primary_evidence_key": "error_message",
    "candidate_evidence": candidate_evidence,
  }
  assert candidate_evidence["primary"]["form_control"][
    "native_validity"
  ] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
  }
  assert candidate_evidence["primary"]["error_message"] == {
    "selector": "p#details-phone-error",
    "text": "Phone is optional.",
    "relationship_type": "describes",
    "method": "aria-describedby",
  }
  error_context = candidate_evidence["supporting"][
    "error_message_context_v1"
  ]
  assert error_context["control"]["selector"] == "input#details-phone"
  assert error_context["control"]["value_state"] == "empty"
  assert error_context["control"]["native_validity"] == {
    "valid": False,
    "value_missing": True,
    "type_mismatch": False,
  }


def test_co_sem_027_requires_captured_returns_destination_context():
  registry = load_benchmark_registry(REGISTRY)
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }
  variant = variants["co-sem-027"]
  expected_evidence = variant["expected_evidence"]

  assert variant["profile"] == "checkout-co-sem-027"
  assert variant["graph_context_needed"] == "required_destination_state_evidence"
  assert variant["expected_state"] == {
    "benchmark_state_ids": ["CO-S001"],
    "routes": ["/products"],
  }
  assert "destination_context" not in expected_evidence
  candidate_evidence = expected_evidence["candidate_evidence"]
  assert candidate_evidence["primary"]["link"] == {
    "tag": "a",
    "text": "Shipping information",
    "accessible_name": "Shipping information",
    "href": "http://127.0.0.1:8771/returns-and-refunds.html",
  }
  supporting = candidate_evidence["supporting"]
  assert supporting["link_destination_context_v1"] == {
    "schema_version": "link_destination_context_v1",
    "raw_href": "http://127.0.0.1:8771/returns-and-refunds.html",
    "resolved_path": "/returns-and-refunds.html",
    "match_status": "external_or_out_of_scope",
  }
  assert supporting["destination_state_context_v1"] == {
    "schema_version": "destination_state_context_v1",
    "match_basis": ["data_testid"],
    "match_count": 1,
    "destinations": [
      {
        "target_route": "/returns-and-refunds.html",
        "target_title": "Returns and refunds",
        "action_type": "click",
        "trigger": {
          "data_testid": "support-returns",
          "href": "http://127.0.0.1:8771/returns-and-refunds.html",
          "text": "Shipping information",
          "accessible_name": "Shipping information",
        },
        "target_primary_headings": [
          {
            "level": 1,
            "tag": "h1",
            "text": "Returns and refunds",
            "accessible_name": "Returns and refunds",
          }
        ],
      }
    ],
  }


def test_co_sem_027_matcher_rejects_destination_counterfactuals():
  registry = load_benchmark_registry(REGISTRY)
  variant = next(
    item for item in registry["variants"] if item["variant_id"] == "co-sem-027"
  )
  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]
  expected_routes = variant["expected_state"]["routes"]
  seeded = {
    "candidate_type": "link-text-mismatch",
    "state_context": {
      "route": "/products",
      "url": "http://127.0.0.1:4173/products",
      "benchmark_state_id": "CO-S001",
    },
    "evidence": deepcopy(expected_evidence["candidate_evidence"]),
  }
  seeded["evidence"]["primary"]["link"]["selector"] = (
    '[data-testid="support-returns"]'
  )

  def matches(candidate: dict, *, canonical_state_matches: bool = True) -> bool:
    primary = candidate["evidence"]["primary"]["link"]
    route_matches = _candidate_route_matches(candidate, expected_routes)
    return all(
      (
        candidate["candidate_type"] == variant["candidate_type"],
        _element_matches_expected(primary, expected_evidence, record=candidate),
        _candidate_matches_expected_evidence(candidate, expected_evidence),
        _candidate_matches_expected_destination(candidate, expected_candidate),
        route_matches,
        _state_matches_expected_constraints(
          has_routes=True,
          route_matches=route_matches,
          has_benchmark_state_ids=True,
          benchmark_matches=canonical_state_matches,
        ),
      )
    )

  def destination(candidate: dict) -> dict:
    return candidate["evidence"]["supporting"][
      "destination_state_context_v1"
    ]["destinations"][0]

  assert matches(seeded)

  legitimate_destination = deepcopy(seeded)
  legitimate_target = destination(legitimate_destination)
  legitimate_target["target_route"] = "/shipping-information.html"
  legitimate_target["target_title"] = "Shipping information"
  legitimate_target["target_primary_headings"][0]["text"] = (
    "Shipping information"
  )
  legitimate_target["target_primary_headings"][0]["accessible_name"] = (
    "Shipping information"
  )
  assert not matches(legitimate_destination)

  unrelated_destination = deepcopy(seeded)
  unrelated_target = destination(unrelated_destination)
  unrelated_target["target_route"] = "/order-tracking.html"
  unrelated_target["target_title"] = "Order tracking"
  unrelated_target["target_primary_headings"][0]["text"] = "Order tracking"
  unrelated_target["target_primary_headings"][0]["accessible_name"] = (
    "Order tracking"
  )
  assert not matches(unrelated_destination)

  source_only = deepcopy(seeded)
  del source_only["evidence"]["supporting"]["destination_state_context_v1"]
  assert not matches(source_only)

  relevant_text_only = deepcopy(source_only)
  relevant_text_only["evidence"]["supporting"]["context"] = {
    "nearby_text": "Returns and refunds"
  }
  assert not matches(relevant_text_only)

  other_transition = deepcopy(seeded)
  other_trigger = destination(other_transition)["trigger"]
  other_trigger.update(
    {
      "data_testid": "support-shipping",
      "href": "http://127.0.0.1:8771/shipping-information.html",
    }
  )
  assert not matches(other_transition)

  descriptive_only = deepcopy(source_only)
  descriptive_only["evidence"]["supporting"]["destination_context"] = {
    "raw_href": "http://127.0.0.1:8771/returns-and-refunds.html",
    "match_status": "external_or_out_of_scope",
    "target_benchmark_state_id": "CO-S008",
    "target_route": "/returns-and-refunds.html",
    "target_title": "Returns and refunds",
    "target_heading": "Returns and refunds",
  }
  assert not matches(descriptive_only)

  clean = deepcopy(seeded)
  clean["evidence"]["primary"]["link"]["text"] = "Returns and refunds"
  clean["evidence"]["primary"]["link"]["accessible_name"] = (
    "Returns and refunds"
  )
  assert not matches(clean)

  wrong_route = deepcopy(seeded)
  wrong_route["state_context"]["route"] = "/cart"
  wrong_route["state_context"]["url"] = "http://127.0.0.1:4173/cart"
  assert not matches(wrong_route)
  assert not matches(seeded, canonical_state_matches=False)


def test_co_sem_101_uses_semantic_shipping_context_and_stable_destination_path():
  registry = load_benchmark_registry(REGISTRY)
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }
  variant = variants["co-sem-101"]
  expected_candidate = variant["expected_candidate"]
  expected_evidence = variant["expected_evidence"]

  assert variant["profile"] == "checkout-co-sem-101"
  assert variant["graph_context_needed"] == "helpful_not_required"
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "href",
      "subject": "checkout.support.shippingInformation",
    }
  ]
  assert expected_candidate == {
    "candidate_type": "link-text-mismatch",
    "selection_reason": "visible_link_with_text_destination_and_context",
    "type": "link-text-mismatch",
    "text": "Shipping information",
    "accessible_name": "Shipping information",
  }
  assert "selector_hint" not in expected_evidence
  assert "destination_context" not in expected_evidence
  assert expected_evidence["attributes"] == {
    "tag": "a",
    "text": "Shipping information",
    "accessible_name": "Shipping information",
  }
  candidate_evidence = expected_evidence["candidate_evidence"]
  assert candidate_evidence["supporting"]["context"] == {
    "nearby_text": "Learn about delivery times and available shipping options."
  }
  assert candidate_evidence["supporting"]["structure"]["nearest_heading"] == {
    "tag": "h3",
    "text": "Shipping help",
  }
  assert candidate_evidence["supporting"]["link_destination_context_v1"] == {
    "schema_version": "link_destination_context_v1",
    "resolved_path": "/returns-and-refunds.html",
    "match_status": "external_or_out_of_scope",
  }
  serialized_recovery_contract = json.dumps(
    {"expected_candidate": expected_candidate, "expected_evidence": expected_evidence}
  )
  for identity_only_value in (
    "support-shipping",
    "checkout.support.shippingInformation",
    "candidate_id",
    "selector_hint",
    "127.0.0.1:8771",
  ):
    assert identity_only_value not in serialized_recovery_contract


def test_co_sem_102_requires_shipping_source_and_captured_returns_destination():
  registry = load_benchmark_registry(REGISTRY)
  variants = {
    variant["variant_id"]: variant
    for variant in registry["variants"]
  }
  variant = variants["co-sem-102"]
  expected_evidence = variant["expected_evidence"]

  assert variant["profile"] == "checkout-co-sem-102"
  assert variant["graph_context_needed"] == "required"
  assert variant["mutation_targets"] == [
    {
      "mutation_property": "href",
      "subject": "checkout.support.shippingInformation",
    }
  ]
  assert variant["expected_candidate"] == {
    "candidate_type": "link-text-mismatch",
    "selection_reason": "visible_link_with_text_destination_and_context",
    "type": "link-text-mismatch",
    "text": "Shipping information",
    "accessible_name": "Shipping information",
  }
  assert "selector_hint" not in expected_evidence
  candidate_evidence = expected_evidence["candidate_evidence"]
  supporting = candidate_evidence["supporting"]
  assert supporting["context"] == {
    "nearby_text": "Learn about delivery times and available shipping options."
  }
  assert supporting["structure"]["nearest_heading"] == {
    "tag": "h3",
    "text": "Shipping help",
  }
  assert supporting["link_destination_context_v1"] == {
    "schema_version": "link_destination_context_v1",
    "resolved_path": "/resource.html",
    "match_status": "external_or_out_of_scope",
  }
  assert supporting["destination_state_context_v1"] == {
    "schema_version": "destination_state_context_v1",
    "match_count": 1,
    "destinations": [
      {
        "target_route": "/returns-and-refunds.html",
        "target_title": "Returns and refunds",
        "target_primary_headings": [
          {
            "level": 1,
            "tag": "h1",
            "text": "Returns and refunds",
            "accessible_name": "Returns and refunds",
          }
        ],
      }
    ],
  }
  serialized_recovery_contract = json.dumps(candidate_evidence)
  for identity_only_value in (
    "support-shipping",
    "checkout.support.shippingInformation",
    "candidate_id",
    "selector_hint",
    "127.0.0.1:8771",
  ):
    assert identity_only_value not in serialized_recovery_contract


def test_registry_family_files_are_declared_and_type_consistent():
  manifest = _manifest()
  family_files = manifest["family_files"]

  assert len(family_files) == 15
  assert "families/table-header-association-mismatch.json" in family_files
  assert "families/video-captions-inaccurate.json" in family_files

  counts: dict[str, int] = {}
  for family_file in family_files:
    family = json.loads((REGISTRY.parent / family_file).read_text(encoding="utf-8"))
    candidate_type = family["candidate_type"]
    variants = family["variants"]
    assert family_file == f"families/{candidate_type}.json"
    assert variants
    assert all(variant["candidate_type"] == candidate_type for variant in variants)
    counts[candidate_type] = len(variants)

  assert counts == EXPECTED_FAMILY_COUNTS


def test_registry_loader_is_independent_of_current_working_directory(tmp_path, monkeypatch):
  monkeypatch.chdir(tmp_path)

  registry = load_benchmark_registry(REGISTRY)

  assert len(registry["variants"]) == 163
  assert len(registry["seeded_configurations"]) == 162


def test_registry_loader_rejects_family_candidate_type_mismatch(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_dir = tmp_path / "families"
  family_dir.mkdir()
  manifest.write_text(
    json.dumps(
      {
        "family_files": ["families/button-label-mismatch.json"],
        "explicit_seeded_configurations": [],
      }
    ),
    encoding="utf-8",
  )
  (family_dir / "button-label-mismatch.json").write_text(
    json.dumps(
      {
        "candidate_type": "button-label-mismatch",
        "variants": [
          {
            "variant_id": "co-sem-999",
            "candidate_type": "link-text-mismatch",
          }
        ],
      }
    ),
    encoding="utf-8",
  )

  with pytest.raises(ValueError, match="candidate_type mismatch"):
    load_benchmark_registry(manifest)


def test_registry_loader_rejects_duplicate_variant_ids(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_dir = tmp_path / "families"
  family_dir.mkdir()
  manifest.write_text(
    json.dumps(
      {
        "family_files": [
          "families/button-label-mismatch.json",
          "families/link-text-mismatch.json",
        ],
        "explicit_seeded_configurations": [],
      }
    ),
    encoding="utf-8",
  )
  for candidate_type in ("button-label-mismatch", "link-text-mismatch"):
    (family_dir / f"{candidate_type}.json").write_text(
      json.dumps(
        {
          "candidate_type": candidate_type,
          "variants": [
            {
              "variant_id": "co-sem-999",
              "candidate_type": candidate_type,
            }
          ],
        }
      ),
      encoding="utf-8",
    )

  with pytest.raises(ValueError, match="Duplicate registry variant_id"):
    load_benchmark_registry(manifest)


def _write_family(path: Path, *variant_ids: str) -> None:
  path.parent.mkdir()
  path.write_text(
    json.dumps(
      {
        "candidate_type": "button-label-mismatch",
        "variants": [
          {
            "variant_id": variant_id,
            "candidate_type": "button-label-mismatch",
          }
          for variant_id in variant_ids
        ],
      }
    ),
    encoding="utf-8",
  )


def test_registry_loader_rejects_unknown_explicit_seed_references(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_path = tmp_path / "families" / "button-label-mismatch.json"
  manifest.write_text(
    json.dumps(
      {
        "family_files": ["families/button-label-mismatch.json"],
        "explicit_seeded_configurations": [
          {
            "configuration_id": "checkout-co-sem-998",
            "app": "checkout-flow",
            "seed_ids": ["co-sem-998"],
          }
        ],
      }
    ),
    encoding="utf-8",
  )
  _write_family(family_path, "co-sem-999")

  with pytest.raises(ValueError, match="references unknown seed ids"):
    load_benchmark_registry(manifest)


def test_registry_loader_rejects_duplicate_explicit_configuration_ids(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_path = tmp_path / "families" / "button-label-mismatch.json"
  manifest.write_text(
    json.dumps(
      {
        "family_files": ["families/button-label-mismatch.json"],
        "explicit_seeded_configurations": [
          {
            "configuration_id": "checkout-special",
            "seed_ids": ["co-sem-998"],
          },
          {
            "configuration_id": "checkout-special",
            "seed_ids": ["co-sem-999"],
          },
        ],
      }
    ),
    encoding="utf-8",
  )
  _write_family(family_path, "co-sem-998", "co-sem-999")

  with pytest.raises(ValueError, match="Duplicate registry configuration_id"):
    load_benchmark_registry(manifest)


def test_registry_loader_rejects_overlapping_explicit_seed_ownership(tmp_path):
  manifest = tmp_path / "benchmark-case-registry.json"
  family_path = tmp_path / "families" / "button-label-mismatch.json"
  manifest.write_text(
    json.dumps(
      {
        "family_files": ["families/button-label-mismatch.json"],
        "explicit_seeded_configurations": [
          {
            "configuration_id": "checkout-special-a",
            "seed_ids": ["co-sem-999"],
          },
          {
            "configuration_id": "checkout-special-b",
            "seed_ids": ["co-sem-999"],
          },
        ],
      }
    ),
    encoding="utf-8",
  )
  _write_family(family_path, "co-sem-999")

  with pytest.raises(ValueError, match="already-owned seed ids"):
    load_benchmark_registry(manifest)
