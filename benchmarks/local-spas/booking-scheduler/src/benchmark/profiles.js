import {
  BOOKING_BENCHMARK_SEEDS,
  BOOKING_BENCHMARK_SEED_IDS,
  resolveBookingSeedIds,
} from "./seeds.js";

export const BOOKING_PROFILE_GLOBAL = "__ACCESSGRAPH_BOOKING_PROFILE__";
export const BOOKING_CLEAN_PROFILE = "booking-clean";
export const BOOKING_BS_SEM_112_PROFILE = "booking-bs-sem-112";
export const BOOKING_BS_SEM_113_PROFILE = "booking-bs-sem-113";
export const BOOKING_BS_SEM_114_PROFILE = "booking-bs-sem-114";
export const BOOKING_BS_SEM_115_PROFILE = "booking-bs-sem-115";
export const BOOKING_BS_SEM_116_PROFILE = "booking-bs-sem-116";
export const BOOKING_BS_SEM_117_PROFILE = "booking-bs-sem-117";
export const BOOKING_BS_SEM_118_PROFILE = "booking-bs-sem-118";
export const BOOKING_BS_SEM_119_PROFILE = "booking-bs-sem-119";
export const BOOKING_BS_SEM_120_PROFILE = "booking-bs-sem-120";
export const BOOKING_BS_SEM_121_PROFILE = "booking-bs-sem-121";
export const BOOKING_BS_SEM_122_PROFILE = "booking-bs-sem-122";
export const BOOKING_BS_SEM_123_PROFILE = "booking-bs-sem-123";
export const BOOKING_BS_SEM_124_PROFILE = "booking-bs-sem-124";
export const BOOKING_BS_SEM_125_PROFILE = "booking-bs-sem-125";
export const BOOKING_BS_SEM_126_PROFILE = "booking-bs-sem-126";
export const BOOKING_BS_SEM_127_PROFILE = "booking-bs-sem-127";
export const BOOKING_BS_SEM_128_PROFILE = "booking-bs-sem-128";
export const BOOKING_BS_SEM_129_PROFILE = "booking-bs-sem-129";
export const BOOKING_BS_SEM_130_PROFILE = "booking-bs-sem-130";
export const BOOKING_BS_SEM_131_PROFILE = "booking-bs-sem-131";
export const BOOKING_BS_SEM_132_PROFILE = "booking-bs-sem-132";
export const BOOKING_BS_SEM_133_PROFILE = "booking-bs-sem-133";
export const BOOKING_BS_SEM_134_PROFILE = "booking-bs-sem-134";
export const BOOKING_BS_SEM_135_PROFILE = "booking-bs-sem-135";
export const BOOKING_BS_SEM_136_PROFILE = "booking-bs-sem-136";
export const BOOKING_BS_SEM_137_PROFILE = "booking-bs-sem-137";
export const BOOKING_BS_SEM_138_PROFILE = "booking-bs-sem-138";
export const BOOKING_BS_SEM_139_PROFILE = "booking-bs-sem-139";
export const BOOKING_BS_SEM_140_PROFILE = "booking-bs-sem-140";
export const BOOKING_BS_SEM_141_PROFILE = "booking-bs-sem-141";
export const BOOKING_BS_SEM_142_PROFILE = "booking-bs-sem-142";
export const BOOKING_BS_SEM_143_PROFILE = "booking-bs-sem-143";
export const BOOKING_BS_SEM_144_PROFILE = "booking-bs-sem-144";
export const BOOKING_BS_SEM_145_PROFILE = "booking-bs-sem-145";
export const BOOKING_BS_SEM_147_PROFILE = "booking-bs-sem-147";
export const BOOKING_BS_SEM_148_PROFILE = "booking-bs-sem-148";
export const BOOKING_BS_SEM_149_PROFILE = "booking-bs-sem-149";
export const BOOKING_BS_SEM_150_PROFILE = "booking-bs-sem-150";
export const BOOKING_BS_SEM_151_PROFILE = "booking-bs-sem-151";
export const BOOKING_BS_SEM_152_PROFILE = "booking-bs-sem-152";
export const BOOKING_BS_SEM_153_PROFILE = "booking-bs-sem-153";
export const BOOKING_BS_SEM_154_PROFILE = "booking-bs-sem-154";
export const BOOKING_BS_SEM_155_PROFILE = "booking-bs-sem-155";
export const BOOKING_BS_SEM_156_PROFILE = "booking-bs-sem-156";
export const BOOKING_BS_SEM_157_PROFILE = "booking-bs-sem-157";
export const BOOKING_BS_SEM_158_PROFILE = "booking-bs-sem-158";
export const BOOKING_BS_SEM_159_PROFILE = "booking-bs-sem-159";
export const BOOKING_BS_SEM_160_PROFILE = "booking-bs-sem-160";
export const BOOKING_BS_SEM_161_PROFILE = "booking-bs-sem-161";
export const BOOKING_BS_SEM_162_PROFILE = "booking-bs-sem-162";
export const BOOKING_BS_SEM_163_PROFILE = "booking-bs-sem-163";
export const BOOKING_BS_SEM_163_CLEAN_PROFILE = "booking-bs-sem-163-clean";

export function getBookingCaseFeatures(profileId = getConfiguredBookingProfileId()) {
  return {
    previousSlotHeading:
      profileId === BOOKING_BS_SEM_163_CLEAN_PROFILE ||
      profileId === BOOKING_BS_SEM_163_PROFILE,
  };
}

export const BOOKING_PROFILES = Object.freeze({
  [BOOKING_CLEAN_PROFILE]: Object.freeze([]),
  [BOOKING_BS_SEM_112_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.slot0900AccessibleName1300,
  ]),
  [BOOKING_BS_SEM_113_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.slot1400AccessibleNameJune16,
  ]),
  [BOOKING_BS_SEM_114_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewChangeServiceTextChangeAppointment,
  ]),
  [BOOKING_BS_SEM_115_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewChangeAppointmentActivationServices,
  ]),
  [BOOKING_BS_SEM_116_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.consultationServiceNameRepairAssessment,
  ]),
  [BOOKING_BS_SEM_117_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.slot0900AriaPressedFalse,
  ]),
  [BOOKING_BS_SEM_118_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewServiceHeadingDateAndTime,
  ]),
  [BOOKING_BS_SEM_119_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.phoneValidationMessageSchedulePrerequisite,
  ]),
  [BOOKING_BS_SEM_120_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewCancellationLinkHrefRescheduling,
  ]),
  [BOOKING_BS_SEM_121_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewChangeServiceAccessibleNameCancellation,
  ]),
  [BOOKING_BS_SEM_122_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationDirectionsTextContactClinic,
  ]),
  [BOOKING_BS_SEM_123_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.detailsContinueAccessibleNameConfirmsNow,
  ]),
  [BOOKING_BS_SEM_124_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewConfirmActivationDetails,
  ]),
  [BOOKING_BS_SEM_125_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationBookAnotherTextViewAppointment,
  ]),
  [BOOKING_BS_SEM_126_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.servicesContinueTextDetails,
  ]),
  [BOOKING_BS_SEM_127_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.scheduleContinueTextConfirmBooking,
  ]),
  [BOOKING_BS_SEM_128_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.appointmentDateLabelTextAppointmentTime,
  ]),
  [BOOKING_BS_SEM_129_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.phoneLabelTextEmail,
  ]),
  [BOOKING_BS_SEM_130_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.accessibilityNeedsLabelTextPhone,
  ]),
  [BOOKING_BS_SEM_131_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.servicesPageHeadingCustomerDetails,
  ]),
  [BOOKING_BS_SEM_132_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.slotListHeadingJune18,
  ]),
  [BOOKING_BS_SEM_133_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewHeadingConfirmed,
  ]),
  [BOOKING_BS_SEM_134_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.directionsHeadingEmailAndPhone,
  ]),
  [BOOKING_BS_SEM_135_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.slot1300AriaPressedTrue,
  ]),
  [BOOKING_BS_SEM_136_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.scheduleProgressAriaCurrentFalse,
  ]),
  [BOOKING_BS_SEM_137_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationProgressAriaCurrentStep,
  ]),
  [BOOKING_BS_SEM_138_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.fullNameValidationMessageEmailRequired,
  ]),
  [BOOKING_BS_SEM_139_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.emailValidationMessageFormatInvalid,
  ]),
  [BOOKING_BS_SEM_140_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.phoneValidationMessageOptional,
  ]),
  [BOOKING_BS_SEM_141_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.generalNavigationAccessibleNameBookingProgress,
  ]),
  [BOOKING_BS_SEM_142_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.progressNavigationAccessibleNameHelpPolicies,
  ]),
  [BOOKING_BS_SEM_143_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.serviceSelectionAccessibleNameCurrentBookingSummary,
  ]),
  [BOOKING_BS_SEM_144_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewSummaryAccessibleNameCustomerDetails,
  ]),
  [BOOKING_BS_SEM_145_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS
      .confirmationProviderAccessibleNameCustomerContactDetails,
  ]),
  [BOOKING_BS_SEM_147_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.detailsDocumentTitleHelpPolicies,
  ]),
  [BOOKING_BS_SEM_148_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewDocumentTitleBookingConfirmed,
  ]),
  [BOOKING_BS_SEM_149_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationDocumentTitleConfirmBooking,
  ]),
  [BOOKING_BS_SEM_150_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.helpDocumentTitleScheduleAppointment,
  ]),
  [BOOKING_BS_SEM_151_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.emailAutocompleteUsername,
  ]),
  [BOOKING_BS_SEM_152_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.phoneAutocompleteFaxTel,
  ]),
  [BOOKING_BS_SEM_153_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.fullNameAutocompleteOrganizationTitle,
  ]),
  [BOOKING_BS_SEM_154_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.fullNameAutocompleteGivenName,
  ]),
  [BOOKING_BS_SEM_155_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.cancellationPolicyLangFrench,
  ]),
  [BOOKING_BS_SEM_156_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationSuccessMessageLangSpanish,
  ]),
  [BOOKING_BS_SEM_157_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.preparationInstructionsLangGerman,
  ]),
  [BOOKING_BS_SEM_158_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.arrivalInstructionsLangItalian,
  ]),
  [BOOKING_BS_SEM_159_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.helpPageLangGerman,
  ]),
  [BOOKING_BS_SEM_160_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.confirmationPageLangSpanish,
  ]),
  [BOOKING_BS_SEM_161_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.detailsPageLangGerman,
  ]),
  [BOOKING_BS_SEM_162_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.reviewPageLangFrench,
  ]),
  [BOOKING_BS_SEM_163_CLEAN_PROFILE]: Object.freeze([]),
  [BOOKING_BS_SEM_163_PROFILE]: Object.freeze([
    BOOKING_BENCHMARK_SEEDS.previousSlotHeading,
  ]),
});

export function resolveBookingProfile(
  profileId = getConfiguredBookingProfileId(),
  profiles = BOOKING_PROFILES,
  knownSeedIds = BOOKING_BENCHMARK_SEED_IDS,
) {
  if (profileId === null || profileId === undefined || profileId === "") {
    return Object.freeze([]);
  }

  if (
    typeof profileId !== "string" ||
    !Object.prototype.hasOwnProperty.call(profiles, profileId)
  ) {
    throw new Error(`Unknown Booking benchmark profile: ${String(profileId)}`);
  }

  return resolveBookingSeedIds(profiles[profileId], knownSeedIds);
}

export function getConfiguredBookingProfileId() {
  if (
    typeof window === "undefined" ||
    typeof window[BOOKING_PROFILE_GLOBAL] !== "string"
  ) {
    return "";
  }

  return window[BOOKING_PROFILE_GLOBAL];
}
