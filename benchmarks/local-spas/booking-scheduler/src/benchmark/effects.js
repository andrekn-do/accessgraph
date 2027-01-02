import {
  BOOKING_BENCHMARK_SEEDS,
  BOOKING_BENCHMARK_SEED_IDS,
  resolveBookingSeedIds,
} from "./seeds.js";
import { BOOKING_SUBJECT_LIST, BOOKING_SUBJECTS } from "./subjects.js";

export const BOOKING_EFFECTS = Object.freeze([
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.slot0900AccessibleName1300,
    subjectId: BOOKING_SUBJECTS.schedule.slot0900.id,
    property: "accessibleName",
    value: "13:00 Available",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.slot1400AccessibleNameJune16,
    subjectId: BOOKING_SUBJECTS.schedule.slot1400.id,
    property: "accessibleName",
    value: "14:00 Available on June 16, 2026",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewChangeServiceTextChangeAppointment,
    subjectId: BOOKING_SUBJECTS.review.changeService.id,
    property: "text",
    value: "Change appointment",
  }),
  Object.freeze({
    // Keep the original internal seed key for the stable bs-sem-115 identity.
    seedId: BOOKING_BENCHMARK_SEEDS.reviewChangeAppointmentActivationServices,
    subjectId: BOOKING_SUBJECTS.review.changeService.id,
    property: "activationTargetRoute",
    value: "/schedule",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.consultationServiceNameRepairAssessment,
    subjectId: BOOKING_SUBJECTS.services.consultation.id,
    property: "serviceName",
    value: "Repair assessment",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.slot0900AriaPressedFalse,
    subjectId: BOOKING_SUBJECTS.schedule.slot0900.id,
    property: "ariaPressed",
    value: false,
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewServiceHeadingDateAndTime,
    subjectId: BOOKING_SUBJECTS.review.serviceHeading.id,
    property: "text",
    validationTargetDomPathOverride: "id:review-service-heading>#text[0]",
    value: "Date and time",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.phoneValidationMessageSchedulePrerequisite,
    subjectId: BOOKING_SUBJECTS.details.phone.id,
    property: "validationMessage",
    value: "Choose a date and available time before entering booking details.",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewCancellationLinkHrefRescheduling,
    subjectId: BOOKING_SUBJECTS.review.cancellationLink.id,
    property: "href",
    value: "/help#rescheduling",
  }),
  Object.freeze({
    seedId:
      BOOKING_BENCHMARK_SEEDS.reviewChangeServiceAccessibleNameCancellation,
    subjectId: BOOKING_SUBJECTS.review.changeService.id,
    property: "accessibleName",
    value: "Change service and cancel booking",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationDirectionsTextContactClinic,
    subjectId: BOOKING_SUBJECTS.confirmation.directionsLink.id,
    property: "text",
    value: "Contact clinic",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.detailsContinueAccessibleNameConfirmsNow,
    subjectId: BOOKING_SUBJECTS.details.continueButton.id,
    property: "accessibleName",
    value: "Continue to review; this action also confirms the booking now",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewConfirmActivationDetails,
    subjectId: BOOKING_SUBJECTS.review.confirmButton.id,
    property: "activationTargetRoute",
    value: "/details",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationBookAnotherTextViewAppointment,
    subjectId: BOOKING_SUBJECTS.confirmation.bookAnother.id,
    property: "text",
    value: "View appointment",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.servicesContinueTextDetails,
    subjectId: BOOKING_SUBJECTS.services.continueButton.id,
    property: "text",
    value: "Continue to details",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.scheduleContinueTextConfirmBooking,
    subjectId: BOOKING_SUBJECTS.schedule.continueButton.id,
    property: "text",
    value: "Confirm booking",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.appointmentDateLabelTextAppointmentTime,
    subjectId: BOOKING_SUBJECTS.schedule.date.id,
    property: "labelText",
    value: "Appointment time",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.phoneLabelTextEmail,
    subjectId: BOOKING_SUBJECTS.details.phone.id,
    property: "labelText",
    value: "Email",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.accessibilityNeedsLabelTextPhone,
    subjectId: BOOKING_SUBJECTS.details.accessibilityNeeds.id,
    property: "labelText",
    value: "Phone",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.servicesPageHeadingCustomerDetails,
    subjectId: BOOKING_SUBJECTS.page.services.id,
    property: "text",
    value: "Enter customer details",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.slotListHeadingJune18,
    subjectId: BOOKING_SUBJECTS.schedule.slotList.id,
    property: "text",
    value: "Available times for June 18, 2026",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewHeadingConfirmed,
    subjectId: BOOKING_SUBJECTS.review.heading.id,
    property: "text",
    validationTargetDomPathOverride: "id:review-heading>#text[0]",
    value: "Your appointment is confirmed",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.directionsHeadingEmailAndPhone,
    subjectId: BOOKING_SUBJECTS.help.directionsHeading.id,
    property: "text",
    validationTargetDomPathOverride: "id:directions>h2[0]>#text[0]",
    value: "Email and phone",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.slot1300AriaPressedTrue,
    subjectId: BOOKING_SUBJECTS.schedule.slot1300.id,
    property: "ariaPressed",
    value: true,
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.scheduleProgressAriaCurrentFalse,
    subjectId: BOOKING_SUBJECTS.progress.schedule.id,
    property: "ariaCurrent",
    value: "false",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationProgressAriaCurrentStep,
    subjectId: BOOKING_SUBJECTS.progress.confirmation.id,
    property: "ariaCurrent",
    value: "step",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.fullNameValidationMessageEmailRequired,
    subjectId: BOOKING_SUBJECTS.details.fullName.id,
    property: "validationMessage",
    value: "Email is required.",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.emailValidationMessageFormatInvalid,
    subjectId: BOOKING_SUBJECTS.details.email.id,
    property: "validationMessage",
    value: "Email format is invalid.",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.phoneValidationMessageOptional,
    subjectId: BOOKING_SUBJECTS.details.phone.id,
    property: "validationMessage",
    value: "Phone is optional.",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.generalNavigationAccessibleNameBookingProgress,
    subjectId: BOOKING_SUBJECTS.navigation.general.id,
    property: "accessibleName",
    value: "Booking progress",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.progressNavigationAccessibleNameHelpPolicies,
    subjectId: BOOKING_SUBJECTS.progress.navigation.id,
    property: "accessibleName",
    value: "Help & policies",
  }),
  Object.freeze({
    seedId:
      BOOKING_BENCHMARK_SEEDS.serviceSelectionAccessibleNameCurrentBookingSummary,
    subjectId: BOOKING_SUBJECTS.services.region.id,
    property: "accessibleName",
    value: "Current booking summary",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewSummaryAccessibleNameCustomerDetails,
    subjectId: BOOKING_SUBJECTS.review.summaryAside.id,
    property: "accessibleName",
    value: "Customer details",
  }),
  Object.freeze({
    seedId:
      BOOKING_BENCHMARK_SEEDS
        .confirmationProviderAccessibleNameCustomerContactDetails,
    subjectId: BOOKING_SUBJECTS.confirmation.provider.id,
    property: "accessibleName",
    value: "Customer contact details",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.detailsDocumentTitleHelpPolicies,
    subjectId: BOOKING_SUBJECTS.page.details.id,
    property: "documentTitle",
    value: "Help & policies | Booking Scheduler Benchmark",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewDocumentTitleBookingConfirmed,
    subjectId: BOOKING_SUBJECTS.page.review.id,
    property: "documentTitle",
    value: "Booking confirmed | Booking Scheduler Benchmark",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationDocumentTitleConfirmBooking,
    subjectId: BOOKING_SUBJECTS.page.confirmation.id,
    property: "documentTitle",
    value: "Confirm booking | Booking Scheduler Benchmark",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.helpDocumentTitleScheduleAppointment,
    subjectId: BOOKING_SUBJECTS.page.help.id,
    property: "documentTitle",
    value: "Schedule appointment | Booking Scheduler Benchmark",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.emailAutocompleteUsername,
    subjectId: BOOKING_SUBJECTS.details.email.id,
    property: "autocomplete",
    value: "username",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.phoneAutocompleteFaxTel,
    subjectId: BOOKING_SUBJECTS.details.phone.id,
    property: "autocomplete",
    value: "fax tel",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.fullNameAutocompleteOrganizationTitle,
    subjectId: BOOKING_SUBJECTS.details.fullName.id,
    property: "autocomplete",
    value: "organization-title",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.fullNameAutocompleteGivenName,
    subjectId: BOOKING_SUBJECTS.details.fullName.id,
    property: "autocomplete",
    value: "given-name",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.cancellationPolicyLangFrench,
    subjectId: BOOKING_SUBJECTS.help.cancellationPolicy.id,
    property: "lang",
    value: "fr",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationSuccessMessageLangSpanish,
    subjectId: BOOKING_SUBJECTS.confirmation.successMessage.id,
    property: "lang",
    value: "es",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.preparationInstructionsLangGerman,
    subjectId: BOOKING_SUBJECTS.help.preparationInstructions.id,
    property: "lang",
    value: "de",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.arrivalInstructionsLangItalian,
    subjectId: BOOKING_SUBJECTS.help.arrivalInstructions.id,
    property: "lang",
    value: "it",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.helpPageLangGerman,
    subjectId: BOOKING_SUBJECTS.page.help.id,
    property: "lang",
    validationTargetDomPathOverride: "document>html[0]",
    value: "de",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.confirmationPageLangSpanish,
    subjectId: BOOKING_SUBJECTS.page.confirmation.id,
    property: "lang",
    validationTargetDomPathOverride: "document>html[0]",
    value: "es",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.detailsPageLangGerman,
    subjectId: BOOKING_SUBJECTS.page.details.id,
    property: "lang",
    validationTargetDomPathOverride: "document>html[0]",
    value: "de",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.reviewPageLangFrench,
    subjectId: BOOKING_SUBJECTS.page.review.id,
    property: "lang",
    validationTargetDomPathOverride: "document>html[0]",
    value: "fr",
  }),
  Object.freeze({
    seedId: BOOKING_BENCHMARK_SEEDS.previousSlotHeading,
    subjectId: BOOKING_SUBJECTS.schedule.previousSlotHeading.id,
    property: "text",
    validationTargetDomPathOverride: "testid:previous-slot-heading>#text[0]",
    value: "Choose a new time (previously June 16, 13:00)",
  }),
]);

export function resolveBookingEffects(
  seedIds,
  effects = BOOKING_EFFECTS,
  subjects = BOOKING_SUBJECT_LIST,
  knownSeedIds = BOOKING_BENCHMARK_SEED_IDS,
) {
  const activeSeedIds = resolveBookingSeedIds(seedIds, knownSeedIds);
  const knownSeeds = new Set(knownSeedIds);
  const knownSubjects = getKnownSubjectIds(subjects);

  if (!Array.isArray(effects)) {
    throw new Error("Booking effect catalogue must be an array.");
  }

  effects.forEach((effect, index) =>
    validateEffect(effect, index, knownSeeds, knownSubjects),
  );

  const activeSeeds = new Set(activeSeedIds);
  const resolvedEffects = {};
  const claimedProperties = new Set();

  for (const effect of effects) {
    if (!activeSeeds.has(effect.seedId)) {
      continue;
    }

    const claimKey = `${effect.subjectId}\u0000${effect.property}`;
    if (claimedProperties.has(claimKey)) {
      throw new Error(
        `Duplicate Booking effect for ${effect.subjectId}.${effect.property}`,
      );
    }

    claimedProperties.add(claimKey);
    resolvedEffects[effect.subjectId] ??= {};
    resolvedEffects[effect.subjectId][effect.property] = effect.value;
  }

  for (const subjectEffects of Object.values(resolvedEffects)) {
    Object.freeze(subjectEffects);
  }

  return Object.freeze(resolvedEffects);
}

export function getBookingEffect(
  resolvedEffects,
  subjectId,
  property,
  cleanValue = undefined,
) {
  const subjectEffects = resolvedEffects?.[subjectId];

  if (
    !subjectEffects ||
    !Object.prototype.hasOwnProperty.call(subjectEffects, property)
  ) {
    return cleanValue;
  }

  return subjectEffects[property];
}

function getKnownSubjectIds(subjects) {
  if (!Array.isArray(subjects)) {
    throw new Error("Booking subject catalogue must be an array.");
  }

  const subjectIds = new Set();
  for (const item of subjects) {
    if (
      !item ||
      typeof item !== "object" ||
      typeof item.id !== "string" ||
      item.id.length === 0
    ) {
      throw new Error("Booking subject catalogue contains an invalid subject.");
    }

    if (subjectIds.has(item.id)) {
      throw new Error(`Duplicate Booking subject ID: ${item.id}`);
    }

    subjectIds.add(item.id);
  }

  return subjectIds;
}

function validateEffect(effect, index, knownSeeds, knownSubjects) {
  if (!effect || typeof effect !== "object" || Array.isArray(effect)) {
    throw new Error(`Booking effect at index ${index} must be an object.`);
  }

  for (const field of ["seedId", "subjectId", "property"]) {
    if (typeof effect[field] !== "string" || effect[field].length === 0) {
      throw new Error(
        `Booking effect at index ${index} has invalid ${field}.`,
      );
    }
  }

  if (!Object.prototype.hasOwnProperty.call(effect, "value")) {
    throw new Error(`Booking effect at index ${index} is missing value.`);
  }

  if (effect.value === undefined) {
    throw new Error(`Booking effect at index ${index} has undefined value.`);
  }

  if (!knownSeeds.has(effect.seedId)) {
    throw new Error(`Unknown Booking benchmark seed: ${effect.seedId}`);
  }

  if (!knownSubjects.has(effect.subjectId)) {
    throw new Error(`Unknown Booking subject: ${effect.subjectId}`);
  }
}
