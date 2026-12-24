import {
  FINANCE_BENCHMARK_SEEDS,
  FINANCE_BENCHMARK_SEED_IDS,
  resolveFinanceSeedIds,
} from "./seeds.js";
import { FINANCE_SUBJECT_LIST, FINANCE_SUBJECTS } from "./subjects.js";

// Each effect is {seedId, subjectId, property, value}. Components resolve the
// effect for their subject and otherwise render the clean value.
export const FINANCE_EFFECTS = Object.freeze([
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.tutorialCaptionLargeTransferConsequence,
    subjectId: FINANCE_SUBJECTS.help.tutorialCaptions.id,
    property: "trackSrc",
    value: "/media/transfer-tutorial.en.rev-a.vtt",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.tutorialCaptionWrongButton,
    subjectId: FINANCE_SUBJECTS.help.tutorialCaptions.id,
    property: "trackSrc",
    value: "/media/transfer-tutorial.en.rev-b.vtt",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.tutorialCaptionStepOrderInverted,
    subjectId: FINANCE_SUBJECTS.help.tutorialCaptions.id,
    property: "trackSrc",
    value: "/media/transfer-tutorial.en.rev-c.vtt",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.savingsFebruaryOutHeadersJanuary,
    subjectId: FINANCE_SUBJECTS.statements.savingsFebruaryOut.id,
    property: "headerIds",
    value: "h-savings h-jan h-feb-out",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.everydayMarchInHeadersMoneyOut,
    subjectId: FINANCE_SUBJECTS.statements.everydayMarchIn.id,
    property: "headerIds",
    value: "h-everyday h-mar h-mar-out",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.amountCellsRowHeadersPreviousOrder,
    subjectId: FINANCE_SUBJECTS.transactions.amountCells.id,
    property: "rowHeaderSource",
    value: "previousOrder",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.amountCellsColumnHeaderCategory,
    subjectId: FINANCE_SUBJECTS.transactions.amountCells.id,
    property: "columnHeaderId",
    value: "col-category",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.showFiltersRevealsExportPanel,
    subjectId: FINANCE_SUBJECTS.transactions.showFilters.id,
    property: "controlsPanel",
    value: "export-panel",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.csvExportHeadingPdf,
    subjectId: FINANCE_SUBJECTS.transactions.exportHeading.id,
    property: "text",
    value: "PDF export options",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.downloadStatementMenuCardActions,
    subjectId: FINANCE_SUBJECTS.statements.downloadMenu.id,
    property: "menuItems",
    value: Object.freeze(["Freeze card", "Report card lost", "Order new card"]),
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.yearlyViewShowsMonthlyChart,
    subjectId: FINANCE_SUBJECTS.accounts.viewYearly.id,
    property: "resultView",
    value: "monthly",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.spendingChartAltTravelLargest,
    subjectId: FINANCE_SUBJECTS.accounts.spendingChart.id,
    property: "alt",
    value: "Spending by category; Travel is the largest share at 40 percent.",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.spendingYearlyChartAltMonthlyPeriod,
    subjectId: FINANCE_SUBJECTS.accounts.spendingChart.id,
    property: "yearlyAlt",
    value: "Spending by category this month; Groceries is the largest share at 35 percent.",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.branchMapAltMarktplatz,
    subjectId: FINANCE_SUBJECTS.help.branchMap.id,
    property: "alt",
    value: "Map showing the branch at Marktplatz 3",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.failedStatusIconAltCompleted,
    subjectId: FINANCE_SUBJECTS.transactions.failedIcon.id,
    property: "alt",
    value: "Completed",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.transferSentTitleFailed,
    subjectId: FINANCE_SUBJECTS.page.transferSent.id,
    property: "title",
    value: "Transfer failed | Fennick Bank",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.instantTransferSentTitleStandard,
    subjectId: FINANCE_SUBJECTS.page.transferSent.id,
    property: "instantTitle",
    value: "Standard transfer sent",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.everydayTransactionsTitleSavings,
    subjectId: FINANCE_SUBJECTS.page.transactions.id,
    property: "title",
    value: "Savings account transactions | Fennick Bank",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.notFoundTitleAccountsOverview,
    subjectId: FINANCE_SUBJECTS.page.notFound.id,
    property: "title",
    value: "Accounts overview | Fennick Bank",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.transferTitleSiteNameOnly,
    subjectId: FINANCE_SUBJECTS.page.transfer.id,
    property: "title",
    value: "Fennick Bank",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.navigationNamesSwapped,
    subjectId: FINANCE_SUBJECTS.navigation.primary.id,
    property: "accessibleName",
    value: "Account sections",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.navigationNamesSwapped,
    subjectId: FINANCE_SUBJECTS.navigation.accountSections.id,
    property: "accessibleName",
    value: "Main",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.transactionsMainNamedAccountSettings,
    subjectId: FINANCE_SUBJECTS.transactions.main.id,
    property: "accessibleName",
    value: "Account settings",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.offersRegionNamedSecurityNotices,
    subjectId: FINANCE_SUBJECTS.accounts.offersRegion.id,
    property: "accessibleName",
    value: "Security notices",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.arabicNoticeLangPersian,
    subjectId: FINANCE_SUBJECTS.help.arabicNotice.id,
    property: "lang",
    value: "fa",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.languageDeutschDeclaredFrench,
    subjectId: FINANCE_SUBJECTS.profile.languageDeutsch.id,
    property: "lang",
    value: "fr",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.bilingualNoticeLangsSwapped,
    subjectId: FINANCE_SUBJECTS.help.englishNotice.id,
    property: "lang",
    value: "fr",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.bilingualNoticeLangsSwapped,
    subjectId: FINANCE_SUBJECTS.help.frenchNotice.id,
    property: "lang",
    value: "en",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.marchStatementLinkAprilFile,
    subjectId: FINANCE_SUBJECTS.statements.marchDownload.id,
    property: "href",
    value: "/statements/2026-04.pdf",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.breadcrumbAccountsOpensStatements,
    subjectId: FINANCE_SUBJECTS.transactions.breadcrumbAccounts.id,
    property: "activationTarget",
    value: "/statements",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.paginationPageThreeLoadsPageTwo,
    subjectId: FINANCE_SUBJECTS.transactions.pageThreeLink.id,
    property: "activationTarget",
    value: "/transactions?account=everyday&page=2",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.freezeCardCancelsCard,
    subjectId: FINANCE_SUBJECTS.accounts.freezeCard.id,
    property: "activationResult",
    value: "cancelled",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.payButtonWrongAmount,
    subjectId: FINANCE_SUBJECTS.transfer.payButton.id,
    property: "text",
    value: "Pay 50.00 euros",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.increaseAmountDecreases,
    subjectId: FINANCE_SUBJECTS.transfer.increaseAmount.id,
    property: "stepDelta",
    value: -10,
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.chartSectionHeadingsSwapped,
    subjectId: FINANCE_SUBJECTS.accounts.spendingHeading.id,
    property: "text",
    value: "Income by month",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.chartSectionHeadingsSwapped,
    subjectId: FINANCE_SUBJECTS.accounts.incomeHeading.id,
    property: "text",
    value: "Spending by category",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.completedTransactionsHeadingScheduled,
    subjectId: FINANCE_SUBJECTS.transactions.completedHeading.id,
    property: "text",
    value: "Scheduled transactions",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.searchResultsHeadingEmptyState,
    subjectId: FINANCE_SUBJECTS.transactions.searchResultsHeading.id,
    property: "text",
    value: "No transactions found",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.searchResultsHeadingStaleCount,
    subjectId: FINANCE_SUBJECTS.transactions.searchResultsHeading.id,
    property: "text",
    value: "3 transactions found",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.savedDisplayLanguageDeclaredGerman,
    subjectId: FINANCE_SUBJECTS.profile.displayLanguage.id,
    property: "appliedLang",
    value: "de",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.transferSpeedLegendNotificationPreference,
    subjectId: FINANCE_SUBJECTS.transfer.speedLegend.id,
    property: "text",
    value: "Notification preference",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.recipientAccountLabelStaleAfterInternational,
    subjectId: FINANCE_SUBJECTS.transfer.recipientAccount.id,
    property: "internationalLabel",
    value: "Account number",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.amountAboveBalanceMinimumMessage,
    subjectId: FINANCE_SUBJECTS.transfer.amountValidation.id,
    property: "validationMessage",
    value: "Amount must be at least 1.00 euro.",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.recipientNameSummaryLinkAmount,
    subjectId: FINANCE_SUBJECTS.transfer.recipientNameSummaryLink.id,
    property: "href",
    value: "#amount",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.amountAutocompleteCcExpYear,
    subjectId: FINANCE_SUBJECTS.transfer.amount.id,
    property: "autocomplete",
    value: "cc-exp-year",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.newPasswordAutocompleteCurrent,
    subjectId: FINANCE_SUBJECTS.profile.newPassword.id,
    property: "autocomplete",
    value: "current-password",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.oneTimeCodeAutocompleteTel,
    subjectId: FINANCE_SUBJECTS.profile.oneTimeCode.id,
    property: "autocomplete",
    value: "tel",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.viewSwitchCheckedStaysMonthly,
    subjectId: FINANCE_SUBJECTS.accounts.viewSwitch.id,
    property: "ariaCheckedSource",
    value: "initialSelection",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.paginationCurrentStaysPageOne,
    subjectId: FINANCE_SUBJECTS.transactions.pagination.id,
    property: "currentPageSource",
    value: "firstPage",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.everydayJanuaryInHeadersCorner,
    subjectId: FINANCE_SUBJECTS.statements.everydayJanuaryIn.id,
    property: "headerIds",
    value: "h-everyday h-jan h-account",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.paginationNamedStatementMonths,
    subjectId: FINANCE_SUBJECTS.transactions.pagination.id,
    property: "accessibleName",
    value: "Statement months",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.transactionSearchLabelRecipientIban,
    subjectId: FINANCE_SUBJECTS.transactions.searchInput.id,
    property: "labelText",
    value: "Recipient IBAN",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.newPasswordLengthErrorMissingNumber,
    subjectId: FINANCE_SUBJECTS.profile.newPasswordValidation.id,
    property: "validationMessage",
    value: "Include at least one number.",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.pdfMenuItemNamedPrintStatement,
    subjectId: FINANCE_SUBJECTS.statements.pdfMenuItem.id,
    property: "accessibleName",
    value: "Print statement",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.incomeChartAltWrongMarchValue,
    subjectId: FINANCE_SUBJECTS.accounts.incomeChart.id,
    property: "alt",
    value: "Income by month; March is highest at 2,400 euros.",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.sendCodeSmsSendsEmail,
    subjectId: FINANCE_SUBJECTS.profile.sendCodeSms.id,
    property: "deliveryChannel",
    value: "email",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.paperlessSwitchTogglesMarketing,
    subjectId: FINANCE_SUBJECTS.profile.paperlessSwitch.id,
    property: "toggledSetting",
    value: "marketing",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.sectionsStatementsLinkOpensProfile,
    subjectId: FINANCE_SUBJECTS.accounts.sectionsStatementsLink.id,
    property: "activationTarget",
    value: "/profile",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.repeatRentPrefillsGym,
    subjectId: FINANCE_SUBJECTS.transactions.repeatRent.id,
    property: "repeatedPayment",
    value: "gym",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.renameActionOpensCloseDialog,
    subjectId: FINANCE_SUBJECTS.accounts.renameAction.id,
    property: "opensDialog",
    value: "close",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.showMoreStatementsReplacesList,
    subjectId: FINANCE_SUBJECTS.statements.showMoreStatements.id,
    property: "loadMode",
    value: "replace",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.resetFiltersKeepsCategory,
    subjectId: FINANCE_SUBJECTS.transactions.resetFilters.id,
    property: "keepsCategory",
    value: true,
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.partnerLinkOpensAccounts,
    subjectId: FINANCE_SUBJECTS.help.insurancePartnerLink.id,
    property: "activationTarget",
    value: "/accounts",
  }),
  Object.freeze({
    seedId: FINANCE_BENCHMARK_SEEDS.coffeeCornerDetailsOpensBakeryLane,
    subjectId: FINANCE_SUBJECTS.transactions.coffeeCornerDetails.id,
    property: "activationTarget",
    value: "/transaction-details?id=p01",
  }),
]);

export function resolveFinanceEffects(
  seedIds,
  effects = FINANCE_EFFECTS,
  subjects = FINANCE_SUBJECT_LIST,
  knownSeedIds = FINANCE_BENCHMARK_SEED_IDS,
) {
  const activeSeedIds = resolveFinanceSeedIds(seedIds, knownSeedIds);
  const knownSeeds = new Set(knownSeedIds);
  const knownSubjects = new Set(subjects.map((item) => item.id));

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
        `Duplicate Finance effect for ${effect.subjectId}.${effect.property}`,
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

export function getFinanceEffect(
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

function validateEffect(effect, index, knownSeeds, knownSubjects) {
  if (!effect || typeof effect !== "object" || Array.isArray(effect)) {
    throw new Error(`Finance effect at index ${index} must be an object.`);
  }
  for (const field of ["seedId", "subjectId", "property"]) {
    if (typeof effect[field] !== "string" || effect[field].length === 0) {
      throw new Error(`Finance effect at index ${index} has invalid ${field}.`);
    }
  }
  if (effect.value === undefined) {
    throw new Error(`Finance effect at index ${index} has undefined value.`);
  }
  if (!knownSeeds.has(effect.seedId)) {
    throw new Error(`Unknown Finance benchmark seed: ${effect.seedId}`);
  }
  if (!knownSubjects.has(effect.subjectId)) {
    throw new Error(`Unknown Finance subject: ${effect.subjectId}`);
  }
}

// Re-exported for catalogue tests.
export { FINANCE_BENCHMARK_SEEDS, FINANCE_SUBJECTS };
