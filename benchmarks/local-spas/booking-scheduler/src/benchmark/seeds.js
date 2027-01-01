export const BOOKING_BENCHMARK_SEEDS = Object.freeze({
  slot0900AccessibleName1300: "bs-sem-112",
  slot1400AccessibleNameJune16: "bs-sem-113",
  reviewChangeServiceTextChangeAppointment: "bs-sem-114",
  reviewChangeAppointmentActivationServices: "bs-sem-115",
  consultationServiceNameRepairAssessment: "bs-sem-116",
  slot0900AriaPressedFalse: "bs-sem-117",
  reviewServiceHeadingDateAndTime: "bs-sem-118",
  phoneValidationMessageSchedulePrerequisite: "bs-sem-119",
  reviewCancellationLinkHrefRescheduling: "bs-sem-120",
  reviewChangeServiceAccessibleNameCancellation: "bs-sem-121",
  confirmationDirectionsTextContactClinic: "bs-sem-122",
  detailsContinueAccessibleNameConfirmsNow: "bs-sem-123",
  reviewConfirmActivationDetails: "bs-sem-124",
  confirmationBookAnotherTextViewAppointment: "bs-sem-125",
  servicesContinueTextDetails: "bs-sem-126",
  scheduleContinueTextConfirmBooking: "bs-sem-127",
  appointmentDateLabelTextAppointmentTime: "bs-sem-128",
  phoneLabelTextEmail: "bs-sem-129",
  accessibilityNeedsLabelTextPhone: "bs-sem-130",
  servicesPageHeadingCustomerDetails: "bs-sem-131",
  slotListHeadingJune18: "bs-sem-132",
  reviewHeadingConfirmed: "bs-sem-133",
  directionsHeadingEmailAndPhone: "bs-sem-134",
  slot1300AriaPressedTrue: "bs-sem-135",
  scheduleProgressAriaCurrentFalse: "bs-sem-136",
  confirmationProgressAriaCurrentStep: "bs-sem-137",
  fullNameValidationMessageEmailRequired: "bs-sem-138",
  emailValidationMessageFormatInvalid: "bs-sem-139",
  phoneValidationMessageOptional: "bs-sem-140",
  generalNavigationAccessibleNameBookingProgress: "bs-sem-141",
  progressNavigationAccessibleNameHelpPolicies: "bs-sem-142",
  serviceSelectionAccessibleNameCurrentBookingSummary: "bs-sem-143",
  reviewSummaryAccessibleNameCustomerDetails: "bs-sem-144",
  confirmationProviderAccessibleNameCustomerContactDetails: "bs-sem-145",
  detailsDocumentTitleHelpPolicies: "bs-sem-147",
  reviewDocumentTitleBookingConfirmed: "bs-sem-148",
  confirmationDocumentTitleConfirmBooking: "bs-sem-149",
  helpDocumentTitleScheduleAppointment: "bs-sem-150",
  emailAutocompleteUsername: "bs-sem-151",
  phoneAutocompleteFaxTel: "bs-sem-152",
  fullNameAutocompleteOrganizationTitle: "bs-sem-153",
  fullNameAutocompleteGivenName: "bs-sem-154",
  cancellationPolicyLangFrench: "bs-sem-155",
  confirmationSuccessMessageLangSpanish: "bs-sem-156",
  preparationInstructionsLangGerman: "bs-sem-157",
  arrivalInstructionsLangItalian: "bs-sem-158",
  helpPageLangGerman: "bs-sem-159",
  confirmationPageLangSpanish: "bs-sem-160",
  detailsPageLangGerman: "bs-sem-161",
  reviewPageLangFrench: "bs-sem-162",
  previousSlotHeading: "bs-sem-163",
});

export const BOOKING_BENCHMARK_SEED_IDS = Object.freeze(
  Object.values(BOOKING_BENCHMARK_SEEDS),
);

export function resolveBookingSeedIds(
  requestedSeedIds,
  knownSeedIds = BOOKING_BENCHMARK_SEED_IDS,
) {
  validateSeedIdList(knownSeedIds, "Booking seed catalogue");
  validateSeedIdList(requestedSeedIds, "Booking profile seed list");

  const knownSeeds = new Set(knownSeedIds);
  for (const seedId of requestedSeedIds) {
    if (!knownSeeds.has(seedId)) {
      throw new Error(`Unknown Booking benchmark seed: ${seedId}`);
    }
  }

  return Object.freeze([...requestedSeedIds]);
}

function validateSeedIdList(seedIds, label) {
  if (!Array.isArray(seedIds)) {
    throw new Error(`${label} must be an array.`);
  }

  const seenSeedIds = new Set();
  for (const seedId of seedIds) {
    if (typeof seedId !== "string" || seedId.length === 0) {
      throw new Error(`${label} contains an invalid seed ID.`);
    }

    if (seenSeedIds.has(seedId)) {
      throw new Error(`${label} contains duplicate seed ID: ${seedId}`);
    }

    seenSeedIds.add(seedId);
  }
}
