function subject(id, testId, description, validationTarget = testId) {
  if (Array.isArray(validationTarget)) {
    return Object.freeze({
      id,
      testId,
      description,
      validationTargetTestIds: Object.freeze([...validationTarget]),
    });
  }
  return Object.freeze({ id, testId, description, validationTargetTestId: validationTarget });
}

export const FINANCE_SUBJECTS = Object.freeze({
  page: Object.freeze({
    accounts: subject("finance.page.accounts", "route-accounts", "Accounts overview route page and document title."),
    transactions: subject("finance.page.transactions", "route-transactions", "Transactions route page and document title.", "finance-document"),
    transfer: subject("finance.page.transfer", "route-transfer", "Send-a-transfer route page and document title.", "finance-document"),
    transferReview: subject("finance.page.transferReview", "route-transfer-review", "Transfer review route page and document title."),
    transferSent: subject("finance.page.transferSent", "route-transfer-sent", "Transfer sent route page and document title.", "finance-document"),
    statements: subject("finance.page.statements", "route-statements", "Statements route page and document title."),
    profile: subject("finance.page.profile", "route-profile", "Profile and settings route page and document title."),
    transactionDetails: subject("finance.page.transactionDetails", "route-transaction-details", "Transaction details route page and document title."),
    help: subject("finance.page.help", "route-help", "Help and support route page and document title."),
    notFound: subject("finance.page.notFound", "route-not-found", "Unknown-route page and document title.", "finance-document"),
  }),
  navigation: Object.freeze({
    primary: subject("finance.navigation.primary", "primary-navigation", "Primary site navigation landmark."),
    accountSections: subject("finance.navigation.accountSections", "account-sections-navigation", "Accounts overview sub-navigation landmark."),
  }),
  accounts: Object.freeze({
    sectionsStatementsLink: subject("finance.accounts.sectionsStatementsLink", "sections-statements", "Statements link in the Account sections navigation."),
    renameAction: subject("finance.accounts.renameAction", "action-rename", "Rename account item of the More actions menu."),
    offersRegion: subject("finance.accounts.offersRegion", "offers-region", "Region with cashback and savings offers."),
    spendingHeading: subject("finance.accounts.spendingHeading", "spending-heading", "Spending by category section heading."),
    incomeHeading: subject("finance.accounts.incomeHeading", "income-heading", "Income by month section heading."),
    incomeChart: subject("finance.accounts.incomeChart", "income-chart-image", "Income by month bar chart image."),
    spendingChart: subject("finance.accounts.spendingChart", "spending-chart-image", "Spending by category pie chart image."),
    viewSwitch: subject("finance.accounts.viewSwitch", "view-switch", "Spending chart View segmented control (radio group)."),
    viewYearly: subject("finance.accounts.viewYearly", "view-yearly", "Yearly option of the spending chart view radio group.", ["spending-chart-caption", "spending-chart-image", "spending-legend"]),
    savingsProgress: subject("finance.accounts.savingsProgress", "savings-goal-progress", "Savings goal progress bar."),
    freezeCard: subject("finance.accounts.freezeCard", "freeze-card", "Freeze card button."),
  }),
  transactions: Object.freeze({
    main: subject("finance.transactions.main", "transactions-main", "Transactions page main landmark."),
    breadcrumbAccounts: subject("finance.transactions.breadcrumbAccounts", "breadcrumb-accounts", "Breadcrumb link back to the accounts overview."),
    table: subject("finance.transactions.table", "transactions-table", "Completed transactions table."),
    amountCells: subject(
      "finance.transactions.amountCells",
      null,
      "Amount data cells of the completed transactions table.",
      "transactions-table",
    ),
    dateHeader: subject("finance.transactions.dateHeader", "column-date", "Date column header of the completed transactions table."),
    loadingRegion: subject("finance.transactions.loadingRegion", "transactions-region", "Region that loads the completed transactions."),
    failedIcon: subject("finance.transactions.failedIcon", "failed-status-icon", "Status icon of the failed transaction."),
    completedHeading: subject("finance.transactions.completedHeading", "completed-heading", "Completed transactions section heading."),
    searchInput: subject("finance.transactions.searchInput", "transaction-search-input", "Transaction search field.", "transaction-search-label"),
    searchResultsHeading: subject("finance.transactions.searchResultsHeading", "search-results-heading", "Search results heading."),
    exportHeading: subject("finance.transactions.exportHeading", "export-configuration-heading", "Selected transaction export format heading."),
    showFilters: subject("finance.transactions.showFilters", "show-filters", "Show filters disclosure button.", ["show-filters", "filters-panel", "export-panel"]),
    coffeeCornerDetails: subject("finance.transactions.coffeeCornerDetails", "details-p02", "View details link of the Coffee Corner pending transaction."),
    resetFilters: subject("finance.transactions.resetFilters", "reset-filters", "Reset filters button in the transaction filters."),
    repeatRent: subject("finance.transactions.repeatRent", "repeat-rent", "Repeat this transfer button of the Rent regular payment."),
    pagination: subject("finance.transactions.pagination", "pagination", "Transactions pagination navigation."),
    pageThreeLink: subject("finance.transactions.pageThreeLink", "pagination-page-3", "Pagination link to page 3."),
  }),
  transfer: Object.freeze({
    speedLegend: subject("finance.transfer.speedLegend", "transfer-speed-legend", "Transfer speed radio group legend."),
    recipientAccount: subject("finance.transfer.recipientAccount", "recipient-account", "Recipient account number or IBAN field.", "recipient-account-label"),
    amount: subject("finance.transfer.amount", "amount", "Transfer amount field."),
    amountValidation: subject("finance.transfer.amount.validationMessage", "amount", "Rendered transfer amount validation messages.", ["amount-error", "error-summary-amount"]),
    increaseAmount: subject("finance.transfer.increaseAmount", "increase-amount", "Increase amount stepper button."),
    recipientNameSummaryLink: subject("finance.transfer.recipientNameSummaryLink", "error-summary-recipient-name", "Error summary link for the recipient name."),
    payButton: subject("finance.transfer.payButton", "pay-button", "Pay button on the transfer review step."),
  }),
  statements: Object.freeze({
    summaryTable: subject("finance.statements.summaryTable", "statement-summary-table", "Statement summary table."),
    savingsFebruaryOut: subject("finance.statements.savingsFebruaryOut", "summary-savings-feb-out", "Savings account February money-out cell."),
    everydayJanuaryIn: subject("finance.statements.everydayJanuaryIn", "summary-everyday-jan-in", "Everyday account January money-in cell."),
    everydayMarchIn: subject("finance.statements.everydayMarchIn", "summary-everyday-mar-in", "Everyday account March money-in cell."),
    columnGroups: subject("finance.statements.columnGroups", null, "Statement summary month column groups."),
    marchDownload: subject("finance.statements.marchDownload", "download-2026-03", "March 2026 statement download link."),
    pdfMenuItem: subject("finance.statements.pdfMenuItem", "download-menu-pdf", "PDF item of the Download statement menu."),
    showMoreStatements: subject("finance.statements.showMoreStatements", "show-more-statements", "Show more statements button of the savings statements list."),
    downloadMenu: subject("finance.statements.downloadMenu", "download-statement-menu-button", "Download statement menu button.", ["download-statement-menu"]),
  }),
  profile: Object.freeze({
    dailyLimit: subject("finance.profile.dailyLimit", "daily-limit-slider", "Daily transfer limit slider."),
    languageDeutsch: subject("finance.profile.languageDeutsch", "letters-language-de-label", "Deutsch autonym in the letters language picker."),
    displayLanguage: subject("finance.profile.displayLanguage", "display-language-form", "Display language preference form.", "finance-document"),
    newPassword: subject("finance.profile.newPassword", "new-password", "New password field."),
    newPasswordValidation: subject("finance.profile.newPassword.validationMessage", "new-password", "New password validation message.", "new-password-error"),
    sendCodeSms: subject("finance.profile.sendCodeSms", "send-code-sms", "Send code by SMS button in two-step verification."),
    paperlessSwitch: subject("finance.profile.paperlessSwitch", "paperless-switch", "Paperless statements switch."),
    oneTimeCode: subject("finance.profile.oneTimeCode", "one-time-code", "Two-step verification one-time code field."),
  }),
  help: Object.freeze({
    tutorialCaptions: subject("finance.help.tutorialCaptions", "transfer-tutorial-video", "Transfer tutorial video English captions track."),
    insurancePartnerLink: subject("finance.help.insurancePartnerLink", "insurance-partner-link", "External insurance partner link on Help."),
    branchMap: subject("finance.help.branchMap", "branch-map-image", "Branch map image."),
    arabicNotice: subject("finance.help.arabicNotice", "arabic-support-notice", "Arabic support notice."),
    englishNotice: subject("finance.help.englishNotice", "notice-en", "English paragraph of the bilingual notice."),
    frenchNotice: subject("finance.help.frenchNotice", "notice-fr", "French paragraph of the bilingual notice."),
  }),
});

export const FINANCE_SUBJECT_LIST = Object.freeze(collectSubjects(FINANCE_SUBJECTS));

const subjectIds = FINANCE_SUBJECT_LIST.map((item) => item.id);
if (new Set(subjectIds).size !== subjectIds.length) {
  throw new Error("Finance subject IDs must be unique.");
}

export const FINANCE_SUBJECT_BY_ID = Object.freeze(
  Object.fromEntries(FINANCE_SUBJECT_LIST.map((item) => [item.id, item])),
);

export function getFinanceSubject(subjectId) {
  return FINANCE_SUBJECT_BY_ID[subjectId] ?? null;
}

function collectSubjects(group) {
  return Object.values(group).flatMap((value) =>
    typeof value?.id === "string" ? [value] : collectSubjects(value),
  );
}
