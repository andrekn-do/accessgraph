from __future__ import annotations

import json
import subprocess
from functools import lru_cache
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
BOOKING_SRC = (
  REPO_ROOT / "benchmarks" / "local-spas" / "booking-scheduler" / "src"
)
BOOKING_BENCHMARK_SRC = BOOKING_SRC / "benchmark"


def test_booking_subject_catalogue_is_unique_and_app_local():
  runtime = _scaffolding_runtime()

  assert runtime["subjectCount"] > 0
  assert runtime["subjectCount"] == runtime["uniqueSubjectCount"]
  assert runtime["allSubjectsBookingLocal"] is True
  assert runtime["subjectLookups"] == {
    "confirmationProvider": "booking.confirmation.provider",
    "detailsEmail": "booking.details.email",
    "generalNavigation": "booking.navigation.general",
    "reviewCancellation": "booking.review.cancellationLink",
    "reviewServiceHeading": "booking.review.serviceHeading",
    "reviewSummaryAside": "booking.review.summaryAside",
    "serviceRegion": "booking.services.region",
    "helpCancellationPolicy": "booking.help.cancellationPolicy",
    "helpPreparationInstructions": "booking.help.preparationInstructions",
    "helpArrivalInstructions": "booking.help.arrivalInstructions",
    "schedule0900": "booking.schedule.slot.0900",
    "schedule1400ByTestId": "booking.schedule.slot.1400",
    "unknown": None,
  }


def test_booking_production_catalogues_contain_implemented_profiles():
  runtime = _scaffolding_runtime()

  assert runtime["production"] == {
    "caseProfiles": [
      "booking-bs-sem-112",
      "booking-bs-sem-113",
      "booking-bs-sem-114",
      "booking-bs-sem-115",
      "booking-bs-sem-116",
      "booking-bs-sem-117",
      "booking-bs-sem-118",
      "booking-bs-sem-119",
      "booking-bs-sem-120",
      "booking-bs-sem-121",
      "booking-bs-sem-122",
      "booking-bs-sem-123",
      "booking-bs-sem-124",
      "booking-bs-sem-125",
      "booking-bs-sem-126",
      "booking-bs-sem-127",
      "booking-bs-sem-128",
      "booking-bs-sem-129",
      "booking-bs-sem-130",
      "booking-bs-sem-131",
      "booking-bs-sem-132",
      "booking-bs-sem-133",
      "booking-bs-sem-134",
      "booking-bs-sem-135",
      "booking-bs-sem-136",
      "booking-bs-sem-137",
      "booking-bs-sem-138",
      "booking-bs-sem-139",
      "booking-bs-sem-140",
      "booking-bs-sem-141",
      "booking-bs-sem-142",
      "booking-bs-sem-143",
      "booking-bs-sem-144",
      "booking-bs-sem-145",
      "booking-bs-sem-147",
      "booking-bs-sem-148",
      "booking-bs-sem-149",
      "booking-bs-sem-150",
      "booking-bs-sem-151",
      "booking-bs-sem-152",
      "booking-bs-sem-153",
      "booking-bs-sem-154",
      "booking-bs-sem-155",
      "booking-bs-sem-156",
      "booking-bs-sem-157",
      "booking-bs-sem-158",
      "booking-bs-sem-159",
      "booking-bs-sem-160",
      "booking-bs-sem-161",
      "booking-bs-sem-162",
      "booking-bs-sem-163",
    ],
    "cleanProfile": "booking-clean",
    "effectCount": 51,
    "mutationProfileCount": 51,
    "profileCount": 53,
    "seedCount": 51,
  }


def test_booking_baseline_and_clean_profiles_resolve_no_effects():
  runtime = _scaffolding_runtime()

  assert runtime["baseline"] == {
    "clean": {"effects": {}, "seedIds": []},
    "empty": {"effects": {}, "seedIds": []},
    "null": {"effects": {}, "seedIds": []},
    "undefined": {"effects": {}, "seedIds": []},
  }


def test_booking_bs_sem_112_profile_targets_only_0900_accessible_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem112"] == {
    "effects": {
      "booking.schedule.slot.0900": {
        "accessibleName": "13:00 Available",
      },
    },
    "seedIds": ["bs-sem-112"],
  }


def test_booking_bs_sem_113_profile_targets_only_1400_accessible_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem113"] == {
    "effects": {
      "booking.schedule.slot.1400": {
        "accessibleName": "14:00 Available on June 16, 2026",
      },
    },
    "seedIds": ["bs-sem-113"],
  }


def test_booking_bs_sem_114_profile_targets_only_change_service_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem114"] == {
    "effects": {
      "booking.review.changeService": {
        "text": "Change appointment",
      },
    },
    "seedIds": ["bs-sem-114"],
  }


def test_booking_bs_sem_115_profile_targets_only_change_service_activation():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem115"] == {
    "effects": {
      "booking.review.changeService": {
        "activationTargetRoute": "/schedule",
      },
    },
    "seedIds": ["bs-sem-115"],
  }


def test_booking_bs_sem_116_profile_targets_only_consultation_service_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem116"] == {
    "effects": {
      "booking.services.consultation": {
        "serviceName": "Repair assessment",
      },
    },
    "seedIds": ["bs-sem-116"],
  }


def test_booking_bs_sem_117_profile_targets_only_0900_pressed_state():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem117"] == {
    "effects": {
      "booking.schedule.slot.0900": {
        "ariaPressed": False,
      },
    },
    "seedIds": ["bs-sem-117"],
  }


def test_booking_bs_sem_118_profile_targets_only_review_service_heading_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem118"] == {
    "effects": {
      "booking.review.serviceHeading": {
        "text": "Date and time",
      },
    },
    "seedIds": ["bs-sem-118"],
  }


def test_booking_bs_sem_119_profile_targets_only_phone_validation_message():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem119"] == {
    "effects": {
      "booking.details.phone": {
        "validationMessage": (
          "Choose a date and available time before entering booking details."
        ),
      },
    },
    "seedIds": ["bs-sem-119"],
  }


def test_booking_bs_sem_120_profile_targets_only_cancellation_link_href():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem120"] == {
    "effects": {
      "booking.review.cancellationLink": {
        "href": "/help#rescheduling",
      },
    },
    "seedIds": ["bs-sem-120"],
  }


def test_booking_bs_sem_121_profile_targets_only_change_service_accessible_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem121"] == {
    "effects": {
      "booking.review.changeService": {
        "accessibleName": "Change service and cancel booking",
      },
    },
    "seedIds": ["bs-sem-121"],
  }


def test_booking_bs_sem_122_profile_targets_only_directions_link_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem122"] == {
    "effects": {
      "booking.confirmation.directionsLink": {
        "text": "Contact clinic",
      },
    },
    "seedIds": ["bs-sem-122"],
  }


def test_booking_bs_sem_123_profile_targets_only_details_submit_accessible_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem123"] == {
    "effects": {
      "booking.details.continueButton": {
        "accessibleName": (
          "Continue to review; this action also confirms the booking now"
        ),
      },
    },
    "seedIds": ["bs-sem-123"],
  }


def test_booking_bs_sem_124_profile_targets_only_review_confirm_activation():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem124"] == {
    "effects": {
      "booking.review.confirmButton": {
        "activationTargetRoute": "/details",
      },
    },
    "seedIds": ["bs-sem-124"],
  }


def test_booking_bs_sem_125_profile_targets_only_completion_button_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem125"] == {
    "effects": {
      "booking.confirmation.bookAnother": {
        "text": "View appointment",
      },
    },
    "seedIds": ["bs-sem-125"],
  }


def test_booking_bs_sem_126_profile_targets_only_services_continue_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem126"] == {
    "effects": {
      "booking.services.continueButton": {
        "text": "Continue to details",
      },
    },
    "seedIds": ["bs-sem-126"],
  }


def test_booking_bs_sem_127_profile_targets_only_schedule_continue_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem127"] == {
    "effects": {
      "booking.schedule.continueButton": {
        "text": "Confirm booking",
      },
    },
    "seedIds": ["bs-sem-127"],
  }


def test_booking_bs_sem_128_profile_targets_only_appointment_date_label_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem128"] == {
    "effects": {
      "booking.schedule.date": {
        "labelText": "Appointment time",
      },
    },
    "seedIds": ["bs-sem-128"],
  }


def test_booking_bs_sem_129_profile_targets_only_phone_label_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem129"] == {
    "effects": {
      "booking.details.phone": {
        "labelText": "Email",
      },
    },
    "seedIds": ["bs-sem-129"],
  }


def test_booking_bs_sem_130_profile_targets_only_accessibility_needs_label_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem130"] == {
    "effects": {
      "booking.details.accessibilityNeeds": {
        "labelText": "Phone",
      },
    },
    "seedIds": ["bs-sem-130"],
  }


def test_booking_bs_sem_131_profile_targets_only_services_page_heading_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem131"] == {
    "effects": {
      "booking.page.services": {
        "text": "Enter customer details",
      },
    },
    "seedIds": ["bs-sem-131"],
  }


def test_booking_bs_sem_132_profile_targets_only_slot_list_heading_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem132"] == {
    "effects": {
      "booking.schedule.slotList": {
        "text": "Available times for June 18, 2026",
      },
    },
    "seedIds": ["bs-sem-132"],
  }


def test_booking_bs_sem_133_profile_targets_only_review_heading_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem133"] == {
    "effects": {
      "booking.review.heading": {
        "text": "Your appointment is confirmed",
      },
    },
    "seedIds": ["bs-sem-133"],
  }


def test_booking_bs_sem_134_profile_targets_only_directions_heading_text():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem134"] == {
    "effects": {
      "booking.help.directionsHeading": {
        "text": "Email and phone",
      },
    },
    "seedIds": ["bs-sem-134"],
  }


def test_booking_bs_sem_135_profile_targets_only_1300_pressed_state():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem135"] == {
    "effects": {
      "booking.schedule.slot.1300": {
        "ariaPressed": True,
      },
    },
    "seedIds": ["bs-sem-135"],
  }


def test_booking_bs_sem_136_profile_targets_only_schedule_current_state():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem136"] == {
    "effects": {
      "booking.progress.schedule": {
        "ariaCurrent": "false",
      },
    },
    "seedIds": ["bs-sem-136"],
  }


def test_booking_bs_sem_137_profile_targets_only_confirmation_current_state():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem137"] == {
    "effects": {
      "booking.progress.confirmation": {
        "ariaCurrent": "step",
      },
    },
    "seedIds": ["bs-sem-137"],
  }


def test_booking_bs_sem_138_profile_targets_only_full_name_validation_message():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem138"] == {
    "effects": {
      "booking.details.fullName": {
        "validationMessage": "Email is required.",
      },
    },
    "seedIds": ["bs-sem-138"],
  }


def test_booking_bs_sem_139_profile_targets_only_email_validation_message():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem139"] == {
    "effects": {
      "booking.details.email": {
        "validationMessage": "Email format is invalid.",
      },
    },
    "seedIds": ["bs-sem-139"],
  }


def test_booking_bs_sem_140_profile_targets_only_phone_validation_message():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem140"] == {
    "effects": {
      "booking.details.phone": {
        "validationMessage": "Phone is optional.",
      },
    },
    "seedIds": ["bs-sem-140"],
  }


def test_booking_bs_sem_141_profile_targets_only_general_navigation_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem141"] == {
    "effects": {
      "booking.navigation.general": {
        "accessibleName": "Booking progress",
      },
    },
    "seedIds": ["bs-sem-141"],
  }


def test_booking_bs_sem_142_profile_targets_only_progress_navigation_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem142"] == {
    "effects": {
      "booking.progress.navigation": {
        "accessibleName": "Help & policies",
      },
    },
    "seedIds": ["bs-sem-142"],
  }


def test_booking_bs_sem_143_profile_targets_only_service_region_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem143"] == {
    "effects": {
      "booking.services.region": {
        "accessibleName": "Current booking summary",
      },
    },
    "seedIds": ["bs-sem-143"],
  }


def test_booking_bs_sem_144_profile_targets_only_review_summary_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem144"] == {
    "effects": {
      "booking.review.summaryAside": {
        "accessibleName": "Customer details",
      },
    },
    "seedIds": ["bs-sem-144"],
  }


def test_booking_bs_sem_145_profile_targets_only_confirmation_provider_name():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem145"] == {
    "effects": {
      "booking.confirmation.provider": {
        "accessibleName": "Customer contact details",
      },
    },
    "seedIds": ["bs-sem-145"],
  }


def test_booking_bs_sem_147_profile_targets_only_details_document_title():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem147"] == {
    "effects": {
      "booking.page.details": {
        "documentTitle": "Help & policies | Booking Scheduler Benchmark",
      },
    },
    "seedIds": ["bs-sem-147"],
  }


def test_booking_bs_sem_148_profile_targets_only_review_document_title():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem148"] == {
    "effects": {
      "booking.page.review": {
        "documentTitle": "Booking confirmed | Booking Scheduler Benchmark",
      },
    },
    "seedIds": ["bs-sem-148"],
  }


def test_booking_bs_sem_149_profile_targets_only_confirmation_document_title():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem149"] == {
    "effects": {
      "booking.page.confirmation": {
        "documentTitle": "Confirm booking | Booking Scheduler Benchmark",
      },
    },
    "seedIds": ["bs-sem-149"],
  }


def test_booking_bs_sem_150_profile_targets_only_help_document_title():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem150"] == {
    "effects": {
      "booking.page.help": {
        "documentTitle": (
          "Schedule appointment | Booking Scheduler Benchmark"
        ),
      },
    },
    "seedIds": ["bs-sem-150"],
  }


def test_booking_bs_sem_151_profile_targets_only_email_autocomplete():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem151"] == {
    "effects": {
      "booking.details.email": {
        "autocomplete": "username",
      },
    },
    "seedIds": ["bs-sem-151"],
  }


def test_booking_bs_sem_152_profile_targets_only_phone_autocomplete():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem152"] == {
    "effects": {
      "booking.details.phone": {
        "autocomplete": "fax tel",
      },
    },
    "seedIds": ["bs-sem-152"],
  }


def test_booking_bs_sem_153_profile_targets_only_full_name_autocomplete():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem153"] == {
    "effects": {
      "booking.details.fullName": {
        "autocomplete": "organization-title",
      },
    },
    "seedIds": ["bs-sem-153"],
  }


def test_booking_bs_sem_154_profile_targets_only_full_name_autocomplete():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem154"] == {
    "effects": {
      "booking.details.fullName": {
        "autocomplete": "given-name",
      },
    },
    "seedIds": ["bs-sem-154"],
  }


def test_booking_bs_sem_155_profile_targets_only_cancellation_policy_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem155"] == {
    "effects": {
      "booking.help.cancellationPolicy": {
        "lang": "fr",
      },
    },
    "seedIds": ["bs-sem-155"],
  }


def test_booking_bs_sem_156_profile_targets_only_confirmation_message_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem156"] == {
    "effects": {
      "booking.confirmation.successMessage": {
        "lang": "es",
      },
    },
    "seedIds": ["bs-sem-156"],
  }


def test_booking_bs_sem_157_profile_targets_only_preparation_instructions_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem157"] == {
    "effects": {
      "booking.help.preparationInstructions": {
        "lang": "de",
      },
    },
    "seedIds": ["bs-sem-157"],
  }


def test_booking_bs_sem_158_profile_targets_only_arrival_instructions_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem158"] == {
    "effects": {
      "booking.help.arrivalInstructions": {
        "lang": "it",
      },
    },
    "seedIds": ["bs-sem-158"],
  }


def test_booking_bs_sem_159_profile_targets_only_help_page_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem159"] == {
    "effects": {
      "booking.page.help": {
        "lang": "de",
      },
    },
    "seedIds": ["bs-sem-159"],
  }


def test_booking_bs_sem_160_profile_targets_only_confirmation_page_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem160"] == {
    "effects": {
      "booking.page.confirmation": {
        "lang": "es",
      },
    },
    "seedIds": ["bs-sem-160"],
  }


def test_booking_bs_sem_161_profile_targets_only_details_page_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem161"] == {
    "effects": {
      "booking.page.details": {
        "lang": "de",
      },
    },
    "seedIds": ["bs-sem-161"],
  }


def test_booking_bs_sem_162_profile_targets_only_review_page_language():
  runtime = _scaffolding_runtime()

  assert runtime["bsSem162"] == {
    "effects": {
      "booking.page.review": {
        "lang": "fr",
      },
    },
    "seedIds": ["bs-sem-162"],
  }


def test_booking_previous_time_profiles_share_only_the_feature():
  runtime = _scaffolding_runtime()
  assert runtime["previousSlotProfiles"] == [
    "booking-bs-sem-163-clean",
    "booking-bs-sem-163",
  ]
  assert runtime["bsSem163Clean"] == {"effects": {}, "seedIds": []}
  assert runtime["bsSem163"] == {
    "effects": {
      "booking.schedule.previousSlotHeading": {
        "text": "Choose a new time (previously June 16, 13:00)",
      },
    },
    "seedIds": ["bs-sem-163"],
  }


def test_booking_profile_global_resolves_clean_and_rejects_unknown_values():
  configured = _scaffolding_runtime()["configuredGlobal"]

  assert configured["clean"] == []
  assert configured["unknown"]["ok"] is False
  assert "booking-does-not-exist" in configured["unknown"]["message"]


def test_booking_synthetic_label_profile_targets_one_subject_property():
  runtime = _scaffolding_runtime()

  assert runtime["label"] == {
    "effects": {
      "booking.review.cancellationLink": {
        "visibleText": "Synthetic replacement",
      },
    },
    "exactValue": "Synthetic replacement",
    "seedIds": ["booking-test-seed-label"],
    "unrelatedValue": None,
  }


def test_booking_synthetic_profiles_are_isolated():
  runtime = _scaffolding_runtime()

  assert runtime["state"] == {
    "effects": {
      "booking.progress.review": {
        "ariaCurrent": "step",
      },
    },
    "labelValue": None,
    "seedIds": ["booking-test-seed-state"],
    "stateValue": "step",
  }
  assert runtime["label"]["effects"].get("booking.progress.review") is None


def test_booking_synthetic_multiple_seed_profile_combines_only_its_effects():
  runtime = _scaffolding_runtime()

  assert runtime["multiple"] == {
    "effects": {
      "booking.details.email": {
        "accessibleName": "Synthetic email",
      },
      "booking.review.cancellationLink": {
        "visibleText": "Synthetic replacement",
      },
    },
    "seedIds": [
      "booking-test-seed-label",
      "booking-test-seed-secondary",
    ],
    "stateValue": None,
  }


def test_booking_unknown_profile_and_seed_fail_explicitly():
  failures = _scaffolding_runtime()["failures"]

  assert failures["unknownProfile"]["ok"] is False
  assert "booking-does-not-exist" in failures["unknownProfile"]["message"]
  assert failures["unknownSeed"]["ok"] is False
  assert "booking-test-seed-missing" in failures["unknownSeed"]["message"]


def test_booking_unknown_subject_and_malformed_effect_fail_explicitly():
  failures = _scaffolding_runtime()["failures"]

  assert failures["unknownSubject"]["ok"] is False
  assert "booking.subject.doesNotExist" in failures["unknownSubject"]["message"]
  assert failures["malformedEffect"]["ok"] is False
  assert "property" in failures["malformedEffect"]["message"]


def test_booking_duplicate_subject_property_ownership_fails_explicitly():
  duplicate = _scaffolding_runtime()["failures"]["duplicateEffect"]

  assert duplicate["ok"] is False
  assert "booking.review.cancellationLink.visibleText" in duplicate["message"]


def test_booking_app_resolves_profile_and_effects_once_at_startup():
  app_source = (BOOKING_SRC / "App.jsx").read_text(encoding="utf-8")

  assert app_source.count("getConfiguredBookingProfileId()") == 1
  assert "resolveBookingEffects(resolveBookingProfile(profile))" in app_source
  assert "getBookingCaseFeatures(profile)" in app_source
  assert "const { benchmarkEffects, previousSlotHeading } = useMemo" in app_source
  assert "window.location.pathname" not in (
    BOOKING_BENCHMARK_SRC / "effects.js"
  ).read_text(encoding="utf-8")
  assert "window.location.pathname" not in (
    BOOKING_BENCHMARK_SRC / "profiles.js"
  ).read_text(encoding="utf-8")


def test_booking_production_rendering_has_no_case_or_taxonomy_coupling():
  source_paths = [
    BOOKING_SRC / "App.jsx",
    *BOOKING_SRC.joinpath("components").glob("*.jsx"),
  ]
  source_text = "\n".join(
    path.read_text(encoding="utf-8")
    for path in source_paths
  )
  blocked_tokens = (
    "bs-sem-",
    "co-sem-",
    "tm-sem-",
    "image-alt-not-descriptive",
    "video-captions-inaccurate",
    "lang-mismatch",
    "language-of-parts-mismatch",
    "link-text-mismatch",
    "button-label-mismatch",
    "form-label-mismatch",
    "widget-label-purpose-mismatch",
    "heading-not-descriptive",
    "landmark-purpose-mismatch",
    "page-title-not-descriptive",
    "autocomplete-purpose-mismatch",
    "aria-state-mismatch",
    "table-header-association-mismatch",
    "error-message-mismatch",
    "candidate",
    "violation",
    "taxonomy",
    "expectedViolation",
    "checkout",
    "task-manager",
    "taskManager",
    "__ACCESSGRAPH_CHECKOUT_PROFILE__",
  )

  for token in blocked_tokens:
    assert token not in source_text


@lru_cache(maxsize=1)
def _scaffolding_runtime() -> dict[str, object]:
  script = r"""
    import {
      BOOKING_EFFECTS,
      getBookingEffect,
      resolveBookingEffects,
    } from "./benchmarks/local-spas/booking-scheduler/src/benchmark/effects.js";
    import {
      BOOKING_BS_SEM_112_PROFILE,
      BOOKING_BS_SEM_113_PROFILE,
      BOOKING_BS_SEM_114_PROFILE,
      BOOKING_BS_SEM_115_PROFILE,
      BOOKING_BS_SEM_116_PROFILE,
      BOOKING_BS_SEM_117_PROFILE,
      BOOKING_BS_SEM_118_PROFILE,
      BOOKING_BS_SEM_119_PROFILE,
      BOOKING_BS_SEM_120_PROFILE,
      BOOKING_BS_SEM_121_PROFILE,
      BOOKING_BS_SEM_122_PROFILE,
      BOOKING_BS_SEM_123_PROFILE,
      BOOKING_BS_SEM_124_PROFILE,
      BOOKING_BS_SEM_125_PROFILE,
      BOOKING_BS_SEM_126_PROFILE,
      BOOKING_BS_SEM_127_PROFILE,
      BOOKING_BS_SEM_128_PROFILE,
      BOOKING_BS_SEM_129_PROFILE,
      BOOKING_BS_SEM_130_PROFILE,
      BOOKING_BS_SEM_131_PROFILE,
      BOOKING_BS_SEM_132_PROFILE,
      BOOKING_BS_SEM_133_PROFILE,
      BOOKING_BS_SEM_134_PROFILE,
      BOOKING_BS_SEM_135_PROFILE,
      BOOKING_BS_SEM_136_PROFILE,
      BOOKING_BS_SEM_137_PROFILE,
      BOOKING_BS_SEM_138_PROFILE,
      BOOKING_BS_SEM_139_PROFILE,
      BOOKING_BS_SEM_140_PROFILE,
      BOOKING_BS_SEM_141_PROFILE,
      BOOKING_BS_SEM_142_PROFILE,
      BOOKING_BS_SEM_143_PROFILE,
      BOOKING_BS_SEM_144_PROFILE,
      BOOKING_BS_SEM_145_PROFILE,
      BOOKING_BS_SEM_147_PROFILE,
      BOOKING_BS_SEM_148_PROFILE,
      BOOKING_BS_SEM_149_PROFILE,
      BOOKING_BS_SEM_150_PROFILE,
      BOOKING_BS_SEM_151_PROFILE,
      BOOKING_BS_SEM_152_PROFILE,
      BOOKING_BS_SEM_153_PROFILE,
      BOOKING_BS_SEM_154_PROFILE,
      BOOKING_BS_SEM_155_PROFILE,
      BOOKING_BS_SEM_156_PROFILE,
      BOOKING_BS_SEM_157_PROFILE,
      BOOKING_BS_SEM_158_PROFILE,
      BOOKING_BS_SEM_159_PROFILE,
      BOOKING_BS_SEM_160_PROFILE,
      BOOKING_BS_SEM_161_PROFILE,
      BOOKING_BS_SEM_162_PROFILE,
      BOOKING_BS_SEM_163_PROFILE,
      BOOKING_BS_SEM_163_CLEAN_PROFILE,
      getBookingCaseFeatures,
      BOOKING_CLEAN_PROFILE,
      BOOKING_PROFILE_GLOBAL,
      BOOKING_PROFILES,
      resolveBookingProfile,
    } from "./benchmarks/local-spas/booking-scheduler/src/benchmark/profiles.js";
    import {
      BOOKING_BENCHMARK_SEED_IDS,
    } from "./benchmarks/local-spas/booking-scheduler/src/benchmark/seeds.js";
    import {
      BOOKING_SUBJECT_LIST,
      BOOKING_SUBJECTS,
      getBookingSubject,
      getBookingSubjectByTestId,
    } from "./benchmarks/local-spas/booking-scheduler/src/benchmark/subjects.js";

    const syntheticSeedIds = Object.freeze([
      "booking-test-seed-label",
      "booking-test-seed-state",
      "booking-test-seed-secondary",
    ]);
    const syntheticProfiles = Object.freeze({
      "booking-test-profile-label": Object.freeze([
        "booking-test-seed-label",
      ]),
      "booking-test-profile-state": Object.freeze([
        "booking-test-seed-state",
      ]),
      "booking-test-profile-multiple": Object.freeze([
        "booking-test-seed-label",
        "booking-test-seed-secondary",
      ]),
    });
    const syntheticEffects = Object.freeze([
      Object.freeze({
        seedId: "booking-test-seed-label",
        subjectId: BOOKING_SUBJECTS.review.cancellationLink.id,
        property: "visibleText",
        value: "Synthetic replacement",
      }),
      Object.freeze({
        seedId: "booking-test-seed-state",
        subjectId: BOOKING_SUBJECTS.progress.review.id,
        property: "ariaCurrent",
        value: "step",
      }),
      Object.freeze({
        seedId: "booking-test-seed-secondary",
        subjectId: BOOKING_SUBJECTS.details.email.id,
        property: "accessibleName",
        value: "Synthetic email",
      }),
    ]);

    function resolveSynthetic(profileId) {
      const seedIds = resolveBookingProfile(
        profileId,
        syntheticProfiles,
        syntheticSeedIds,
      );
      return {
        seedIds,
        effects: resolveBookingEffects(
          seedIds,
          syntheticEffects,
          BOOKING_SUBJECT_LIST,
          syntheticSeedIds,
        ),
      };
    }

    function resolveProduction(profileId) {
      const seedIds = resolveBookingProfile(profileId);
      return {
        seedIds,
        effects: resolveBookingEffects(seedIds),
      };
    }

    function attempt(callback) {
      try {
        return { ok: true, value: callback() };
      } catch (error) {
        return { ok: false, message: error.message };
      }
    }

    const label = resolveSynthetic("booking-test-profile-label");
    const state = resolveSynthetic("booking-test-profile-state");
    const multiple = resolveSynthetic("booking-test-profile-multiple");
    const duplicateEffects = [
      syntheticEffects[0],
      {
        seedId: "booking-test-seed-secondary",
        subjectId: BOOKING_SUBJECTS.review.cancellationLink.id,
        property: "visibleText",
        value: "Conflicting replacement",
      },
    ];
    globalThis.window = {
      [BOOKING_PROFILE_GLOBAL]: BOOKING_CLEAN_PROFILE,
    };
    const configuredClean = resolveBookingProfile();
    globalThis.window = {
      [BOOKING_PROFILE_GLOBAL]: "booking-does-not-exist",
    };
    const configuredUnknown = attempt(() => resolveBookingProfile());
    delete globalThis.window;

    const output = {
      subjectCount: BOOKING_SUBJECT_LIST.length,
      uniqueSubjectCount: new Set(
        BOOKING_SUBJECT_LIST.map((subject) => subject.id),
      ).size,
      allSubjectsBookingLocal: BOOKING_SUBJECT_LIST.every((subject) =>
        subject.id.startsWith("booking.")
      ),
      subjectLookups: {
        confirmationProvider:
          getBookingSubjectByTestId("confirmation-provider-summary")?.id ?? null,
        detailsEmail: getBookingSubject("booking.details.email")?.id ?? null,
        generalNavigation:
          getBookingSubjectByTestId("general-navigation")?.id ?? null,
        reviewCancellation:
          getBookingSubject("booking.review.cancellationLink")?.id ?? null,
        reviewServiceHeading:
          getBookingSubject("booking.review.serviceHeading")?.id ?? null,
        reviewSummaryAside:
          getBookingSubjectByTestId("review-booking-summary-aside")?.id ?? null,
        serviceRegion:
          getBookingSubjectByTestId("service-selection-region")?.id ?? null,
        helpCancellationPolicy:
          getBookingSubject("booking.help.cancellationPolicy")?.id ?? null,
        helpPreparationInstructions:
          getBookingSubject("booking.help.preparationInstructions")?.id ?? null,
        helpArrivalInstructions:
          getBookingSubject("booking.help.arrivalInstructions")?.id ?? null,
        schedule0900:
          getBookingSubject("booking.schedule.slot.0900")?.id ?? null,
        schedule1400ByTestId:
          getBookingSubjectByTestId("slot-button-1400")?.id ?? null,
        unknown: getBookingSubject("booking.unknown")?.id ?? null,
      },
      production: {
        caseProfiles: [
          BOOKING_BS_SEM_112_PROFILE,
          BOOKING_BS_SEM_113_PROFILE,
          BOOKING_BS_SEM_114_PROFILE,
          BOOKING_BS_SEM_115_PROFILE,
          BOOKING_BS_SEM_116_PROFILE,
          BOOKING_BS_SEM_117_PROFILE,
          BOOKING_BS_SEM_118_PROFILE,
          BOOKING_BS_SEM_119_PROFILE,
          BOOKING_BS_SEM_120_PROFILE,
          BOOKING_BS_SEM_121_PROFILE,
          BOOKING_BS_SEM_122_PROFILE,
          BOOKING_BS_SEM_123_PROFILE,
          BOOKING_BS_SEM_124_PROFILE,
          BOOKING_BS_SEM_125_PROFILE,
          BOOKING_BS_SEM_126_PROFILE,
          BOOKING_BS_SEM_127_PROFILE,
          BOOKING_BS_SEM_128_PROFILE,
          BOOKING_BS_SEM_129_PROFILE,
          BOOKING_BS_SEM_130_PROFILE,
          BOOKING_BS_SEM_131_PROFILE,
          BOOKING_BS_SEM_132_PROFILE,
          BOOKING_BS_SEM_133_PROFILE,
          BOOKING_BS_SEM_134_PROFILE,
          BOOKING_BS_SEM_135_PROFILE,
          BOOKING_BS_SEM_136_PROFILE,
          BOOKING_BS_SEM_137_PROFILE,
          BOOKING_BS_SEM_138_PROFILE,
          BOOKING_BS_SEM_139_PROFILE,
          BOOKING_BS_SEM_140_PROFILE,
          BOOKING_BS_SEM_141_PROFILE,
          BOOKING_BS_SEM_142_PROFILE,
          BOOKING_BS_SEM_143_PROFILE,
          BOOKING_BS_SEM_144_PROFILE,
          BOOKING_BS_SEM_145_PROFILE,
          BOOKING_BS_SEM_147_PROFILE,
          BOOKING_BS_SEM_148_PROFILE,
          BOOKING_BS_SEM_149_PROFILE,
          BOOKING_BS_SEM_150_PROFILE,
          BOOKING_BS_SEM_151_PROFILE,
          BOOKING_BS_SEM_152_PROFILE,
          BOOKING_BS_SEM_153_PROFILE,
          BOOKING_BS_SEM_154_PROFILE,
          BOOKING_BS_SEM_155_PROFILE,
          BOOKING_BS_SEM_156_PROFILE,
          BOOKING_BS_SEM_157_PROFILE,
          BOOKING_BS_SEM_158_PROFILE,
          BOOKING_BS_SEM_159_PROFILE,
          BOOKING_BS_SEM_160_PROFILE,
          BOOKING_BS_SEM_161_PROFILE,
          BOOKING_BS_SEM_162_PROFILE,
          BOOKING_BS_SEM_163_PROFILE,
        ],
        cleanProfile: BOOKING_CLEAN_PROFILE,
        profileCount: Object.keys(BOOKING_PROFILES).length,
        mutationProfileCount: Object.keys(BOOKING_PROFILES).filter(
          (profileId) => BOOKING_PROFILES[profileId].length > 0,
        ).length,
        seedCount: BOOKING_BENCHMARK_SEED_IDS.length,
        effectCount: BOOKING_EFFECTS.length,
      },
      bsSem112: resolveProduction(BOOKING_BS_SEM_112_PROFILE),
      bsSem113: resolveProduction(BOOKING_BS_SEM_113_PROFILE),
      bsSem114: resolveProduction(BOOKING_BS_SEM_114_PROFILE),
      bsSem115: resolveProduction(BOOKING_BS_SEM_115_PROFILE),
      bsSem116: resolveProduction(BOOKING_BS_SEM_116_PROFILE),
      bsSem117: resolveProduction(BOOKING_BS_SEM_117_PROFILE),
      bsSem118: resolveProduction(BOOKING_BS_SEM_118_PROFILE),
      bsSem119: resolveProduction(BOOKING_BS_SEM_119_PROFILE),
      bsSem120: resolveProduction(BOOKING_BS_SEM_120_PROFILE),
      bsSem121: resolveProduction(BOOKING_BS_SEM_121_PROFILE),
      bsSem122: resolveProduction(BOOKING_BS_SEM_122_PROFILE),
      bsSem123: resolveProduction(BOOKING_BS_SEM_123_PROFILE),
      bsSem124: resolveProduction(BOOKING_BS_SEM_124_PROFILE),
      bsSem125: resolveProduction(BOOKING_BS_SEM_125_PROFILE),
      bsSem126: resolveProduction(BOOKING_BS_SEM_126_PROFILE),
      bsSem127: resolveProduction(BOOKING_BS_SEM_127_PROFILE),
      bsSem128: resolveProduction(BOOKING_BS_SEM_128_PROFILE),
      bsSem129: resolveProduction(BOOKING_BS_SEM_129_PROFILE),
      bsSem130: resolveProduction(BOOKING_BS_SEM_130_PROFILE),
      bsSem131: resolveProduction(BOOKING_BS_SEM_131_PROFILE),
      bsSem132: resolveProduction(BOOKING_BS_SEM_132_PROFILE),
      bsSem133: resolveProduction(BOOKING_BS_SEM_133_PROFILE),
      bsSem134: resolveProduction(BOOKING_BS_SEM_134_PROFILE),
      bsSem135: resolveProduction(BOOKING_BS_SEM_135_PROFILE),
      bsSem136: resolveProduction(BOOKING_BS_SEM_136_PROFILE),
      bsSem137: resolveProduction(BOOKING_BS_SEM_137_PROFILE),
      bsSem138: resolveProduction(BOOKING_BS_SEM_138_PROFILE),
      bsSem139: resolveProduction(BOOKING_BS_SEM_139_PROFILE),
      bsSem140: resolveProduction(BOOKING_BS_SEM_140_PROFILE),
      bsSem141: resolveProduction(BOOKING_BS_SEM_141_PROFILE),
      bsSem142: resolveProduction(BOOKING_BS_SEM_142_PROFILE),
      bsSem143: resolveProduction(BOOKING_BS_SEM_143_PROFILE),
      bsSem144: resolveProduction(BOOKING_BS_SEM_144_PROFILE),
      bsSem145: resolveProduction(BOOKING_BS_SEM_145_PROFILE),
      bsSem147: resolveProduction(BOOKING_BS_SEM_147_PROFILE),
      bsSem148: resolveProduction(BOOKING_BS_SEM_148_PROFILE),
      bsSem149: resolveProduction(BOOKING_BS_SEM_149_PROFILE),
      bsSem150: resolveProduction(BOOKING_BS_SEM_150_PROFILE),
      bsSem151: resolveProduction(BOOKING_BS_SEM_151_PROFILE),
      bsSem152: resolveProduction(BOOKING_BS_SEM_152_PROFILE),
      bsSem153: resolveProduction(BOOKING_BS_SEM_153_PROFILE),
      bsSem154: resolveProduction(BOOKING_BS_SEM_154_PROFILE),
      bsSem155: resolveProduction(BOOKING_BS_SEM_155_PROFILE),
      bsSem156: resolveProduction(BOOKING_BS_SEM_156_PROFILE),
      bsSem157: resolveProduction(BOOKING_BS_SEM_157_PROFILE),
      bsSem158: resolveProduction(BOOKING_BS_SEM_158_PROFILE),
      bsSem159: resolveProduction(BOOKING_BS_SEM_159_PROFILE),
      bsSem160: resolveProduction(BOOKING_BS_SEM_160_PROFILE),
      bsSem161: resolveProduction(BOOKING_BS_SEM_161_PROFILE),
      bsSem162: resolveProduction(BOOKING_BS_SEM_162_PROFILE),
      bsSem163: resolveProduction(BOOKING_BS_SEM_163_PROFILE),
      bsSem163Clean: resolveProduction(BOOKING_BS_SEM_163_CLEAN_PROFILE),
      previousSlotProfiles: Object.keys(BOOKING_PROFILES).filter(
        (id) => getBookingCaseFeatures(id).previousSlotHeading,
      ),
      baseline: {
        undefined: resolveProduction(undefined),
        null: resolveProduction(null),
        empty: resolveProduction(""),
        clean: resolveProduction(BOOKING_CLEAN_PROFILE),
      },
      configuredGlobal: {
        clean: configuredClean,
        unknown: configuredUnknown,
      },
      label: {
        ...label,
        exactValue: getBookingEffect(
          label.effects,
          BOOKING_SUBJECTS.review.cancellationLink.id,
          "visibleText",
        ) ?? null,
        unrelatedValue: getBookingEffect(
          label.effects,
          BOOKING_SUBJECTS.details.email.id,
          "accessibleName",
        ) ?? null,
      },
      state: {
        ...state,
        stateValue: getBookingEffect(
          state.effects,
          BOOKING_SUBJECTS.progress.review.id,
          "ariaCurrent",
        ) ?? null,
        labelValue: getBookingEffect(
          state.effects,
          BOOKING_SUBJECTS.review.cancellationLink.id,
          "visibleText",
        ) ?? null,
      },
      multiple: {
        ...multiple,
        stateValue: getBookingEffect(
          multiple.effects,
          BOOKING_SUBJECTS.progress.review.id,
          "ariaCurrent",
        ) ?? null,
      },
      failures: {
        unknownProfile: attempt(() =>
          resolveBookingProfile(
            "booking-does-not-exist",
            syntheticProfiles,
            syntheticSeedIds,
          )
        ),
        unknownSeed: attempt(() =>
          resolveBookingProfile(
            "booking-test-profile-unknown-seed",
            {
              "booking-test-profile-unknown-seed": [
                "booking-test-seed-missing",
              ],
            },
            syntheticSeedIds,
          )
        ),
        unknownSubject: attempt(() =>
          resolveBookingEffects(
            ["booking-test-seed-label"],
            [{
              seedId: "booking-test-seed-label",
              subjectId: "booking.subject.doesNotExist",
              property: "visibleText",
              value: "Synthetic replacement",
            }],
            BOOKING_SUBJECT_LIST,
            syntheticSeedIds,
          )
        ),
        malformedEffect: attempt(() =>
          resolveBookingEffects(
            ["booking-test-seed-label"],
            [{
              seedId: "booking-test-seed-label",
              subjectId: BOOKING_SUBJECTS.review.cancellationLink.id,
              value: "Synthetic replacement",
            }],
            BOOKING_SUBJECT_LIST,
            syntheticSeedIds,
          )
        ),
        duplicateEffect: attempt(() =>
          resolveBookingEffects(
            [
              "booking-test-seed-label",
              "booking-test-seed-secondary",
            ],
            duplicateEffects,
            BOOKING_SUBJECT_LIST,
            syntheticSeedIds,
          )
        ),
      },
    };

    console.log(JSON.stringify(output));
  """
  completed = subprocess.run(
    ["node", "--input-type=module", "-e", script],
    cwd=REPO_ROOT,
    text=True,
    capture_output=True,
    check=False,
  )
  assert completed.returncode == 0, completed.stderr
  return json.loads(completed.stdout)
