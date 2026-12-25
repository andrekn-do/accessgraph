export const FINANCE_BENCHMARK_SEEDS = Object.freeze({
  tutorialCaptionLargeTransferConsequence: "fp-sem-001",
  tutorialCaptionWrongButton: "fp-sem-002",
  tutorialCaptionStepOrderInverted: "fp-sem-003",
  savingsFebruaryOutHeadersJanuary: "fp-sem-004",
  everydayMarchInHeadersMoneyOut: "fp-sem-005",
  amountCellsRowHeadersPreviousOrder: "fp-sem-007",
  amountCellsColumnHeaderCategory: "fp-sem-008",
  csvExportHeadingPdf: "fp-sem-072",
  showFiltersRevealsExportPanel: "fp-sem-010",
  downloadStatementMenuCardActions: "fp-sem-011",
  yearlyViewShowsMonthlyChart: "fp-sem-012",
  spendingChartAltTravelLargest: "fp-sem-013",
  spendingYearlyChartAltMonthlyPeriod: "fp-sem-069",
  branchMapAltMarktplatz: "fp-sem-014",
  failedStatusIconAltCompleted: "fp-sem-015",
  transferSentTitleFailed: "fp-sem-016",
  instantTransferSentTitleStandard: "fp-sem-071",
  everydayTransactionsTitleSavings: "fp-sem-017",
  notFoundTitleAccountsOverview: "fp-sem-018",
  transferTitleSiteNameOnly: "fp-sem-019",
  navigationNamesSwapped: "fp-sem-020",
  transactionsMainNamedAccountSettings: "fp-sem-021",
  offersRegionNamedSecurityNotices: "fp-sem-022",
  arabicNoticeLangPersian: "fp-sem-023",
  languageDeutschDeclaredFrench: "fp-sem-024",
  bilingualNoticeLangsSwapped: "fp-sem-025",
  marchStatementLinkAprilFile: "fp-sem-026",
  breadcrumbAccountsOpensStatements: "fp-sem-027",
  paginationPageThreeLoadsPageTwo: "fp-sem-028",
  freezeCardCancelsCard: "fp-sem-029",
  payButtonWrongAmount: "fp-sem-031",
  increaseAmountDecreases: "fp-sem-030",
  chartSectionHeadingsSwapped: "fp-sem-032",
  completedTransactionsHeadingScheduled: "fp-sem-033",
  searchResultsHeadingEmptyState: "fp-sem-034",
  savedDisplayLanguageDeclaredGerman: "fp-sem-035",
  transferSpeedLegendNotificationPreference: "fp-sem-036",
  recipientAccountLabelStaleAfterInternational: "fp-sem-037",
  amountAboveBalanceMinimumMessage: "fp-sem-038",
  recipientNameSummaryLinkAmount: "fp-sem-039",
  amountAutocompleteCcExpYear: "fp-sem-044",
  newPasswordAutocompleteCurrent: "fp-sem-045",
  oneTimeCodeAutocompleteTel: "fp-sem-046",
  viewSwitchCheckedStaysMonthly: "fp-sem-047",
  paginationCurrentStaysPageOne: "fp-sem-048",
  everydayJanuaryInHeadersCorner: "fp-sem-049",
  paginationNamedStatementMonths: "fp-sem-050",
  transactionSearchLabelRecipientIban: "fp-sem-051",
  newPasswordLengthErrorMissingNumber: "fp-sem-052",
  pdfMenuItemNamedPrintStatement: "fp-sem-053",
  incomeChartAltWrongMarchValue: "fp-sem-054",
  sendCodeSmsSendsEmail: "fp-sem-058",
  paperlessSwitchTogglesMarketing: "fp-sem-063",
  searchResultsHeadingStaleCount: "fp-sem-065",
  sectionsStatementsLinkOpensProfile: "fp-sem-055",
  repeatRentPrefillsGym: "fp-sem-060",
  renameActionOpensCloseDialog: "fp-sem-062",
  showMoreStatementsReplacesList: "fp-sem-061",
  resetFiltersKeepsCategory: "fp-sem-059",
  partnerLinkOpensAccounts: "fp-sem-057",
  coffeeCornerDetailsOpensBakeryLane: "fp-sem-056",
});

export const FINANCE_BENCHMARK_SEED_IDS = Object.freeze(
  Object.values(FINANCE_BENCHMARK_SEEDS),
);

export function resolveFinanceSeedIds(
  requestedSeedIds,
  knownSeedIds = FINANCE_BENCHMARK_SEED_IDS,
) {
  validateSeedIdList(knownSeedIds, "Finance seed catalogue");
  validateSeedIdList(requestedSeedIds, "Finance profile seed list");

  const knownSeeds = new Set(knownSeedIds);
  for (const seedId of requestedSeedIds) {
    if (!knownSeeds.has(seedId)) {
      throw new Error(`Unknown Finance benchmark seed: ${seedId}`);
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
