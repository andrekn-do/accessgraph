import { useEffect, useMemo, useRef, useState } from "react";
import { getFinanceEffect, resolveFinanceEffects } from "./benchmark/effects.js";
import { getConfiguredFinanceProfileId, getFinanceCaseFeatures, resolveFinanceProfile } from "./benchmark/profiles.js";
import { FINANCE_SUBJECTS } from "./benchmark/subjects.js";
import { AccountsPage } from "./components/AccountsPage.jsx";
import { AppHeader } from "./components/AppHeader.jsx";
import { HelpPage } from "./components/HelpPage.jsx";
import { NotFoundPage } from "./components/NotFoundPage.jsx";
import { ProfilePage } from "./components/ProfilePage.jsx";
import { StatementsPage } from "./components/StatementsPage.jsx";
import { TransactionsPage } from "./components/TransactionsPage.jsx";
import {
  TransferPage,
  TransferReviewPage,
  TransferSentPage,
  createEmptyTransferDraft,
} from "./components/TransferPages.jsx";
import { BANK_NAME, formatEuros, getAccount, getPendingTransaction } from "./data/fixtures.js";
import { TransactionDetailsPage } from "./components/TransactionDetailsPage.jsx";
import {
  publishResolvedFinanceCleanInitialState,
  resolveFinanceCleanInitialState,
} from "./validation/cleanInitialState.js";

const ROUTE_IDS = {
  "/accounts": "accounts",
  "/transactions": "transactions",
  "/transfer": "transfer",
  "/transfer/review": "transferReview",
  "/transfer/sent": "transferSent",
  "/statements": "statements",
  "/profile": "profile",
  "/help": "help",
  "/transaction-details": "transactionDetails",
};

const MAIN_LABELS = {
  accounts: "Accounts",
  transactions: "Transactions",
  transfer: "Transfer",
  transferReview: "Transfer",
  transferSent: "Transfer",
  statements: "Statements",
  profile: "Profile",
  help: "Help",
  transactionDetails: "Transactions",
  notFound: "Page not found",
};

function normalizePath(pathname) {
  const trimmed = pathname.length > 1 ? pathname.replace(/\/+$/, "") : pathname;
  return trimmed || "/";
}

function readLocation() {
  let path = normalizePath(window.location.pathname);
  if (path === "/") {
    path = "/accounts";
    window.history.replaceState({}, "", "/accounts");
  }
  return { path, search: window.location.search };
}

export default function App() {
  const financeProfileId = useMemo(() => getConfiguredFinanceProfileId(), []);
  const benchmarkEffects = useMemo(
    () => resolveFinanceEffects(resolveFinanceProfile(financeProfileId)),
    [financeProfileId],
  );
  const cleanInitialState = useMemo(
    () => resolveFinanceCleanInitialState(financeProfileId),
    [financeProfileId],
  );
  publishResolvedFinanceCleanInitialState(cleanInitialState);
  const [location, setLocation] = useState(readLocation);
  const [displayLanguage, setDisplayLanguage] = useState("en");
  const [documentLang, setDocumentLang] = useState("en");
  const [transferDraft, setTransferDraft] = useState(createEmptyTransferDraft);
  const [transferStage, setTransferStage] = useState("form");
  const [transferNotice, setTransferNotice] = useState("");
  const hasMountedRef = useRef(false);

  let routeId = ROUTE_IDS[location.path] ?? "notFound";
  if (routeId === "transferReview" && transferStage !== "review") {
    routeId = "transfer";
  }
  if (routeId === "transferSent" && transferStage !== "sent") {
    routeId = "transfer";
  }

  const searchParams = new URLSearchParams(location.search);
  const accountId = getAccount(searchParams.get("account"))
    ? searchParams.get("account")
    : "everyday";
  const { speedSpecificReceipt, exportConfiguration } = getFinanceCaseFeatures(financeProfileId);
  let pageTitle = getPageTitle(routeId, accountId, displayLanguage, searchParams);
  if (routeId === "transferSent" && speedSpecificReceipt) {
    pageTitle = transferDraft.speed === "instant"
      ? getFinanceEffect(benchmarkEffects, FINANCE_SUBJECTS.page.transferSent.id, "instantTitle", "Instant transfer sent")
      : "Standard transfer sent";
  }
  const documentTitle = getFinanceEffect(
    benchmarkEffects,
    FINANCE_SUBJECTS.page[routeId].id,
    "title",
    `${pageTitle} | ${BANK_NAME}`,
  );
  const mainLabel = getFinanceEffect(
    benchmarkEffects,
    routeId === "transactions" ? FINANCE_SUBJECTS.transactions.main.id : "",
    "accessibleName",
    displayLanguage === "de" && routeId === "profile" ? "Profil" : MAIN_LABELS[routeId],
  );

  useEffect(() => {
    function handlePopState() {
      setLocation({
        path: normalizePath(window.location.pathname),
        search: window.location.search,
      });
    }
    window.addEventListener("popstate", handlePopState);
    return () => window.removeEventListener("popstate", handlePopState);
  }, []);

  useEffect(() => {
    document.title = documentTitle;
    document.documentElement.lang = documentLang;
  }, [documentTitle, documentLang]);

  useEffect(() => {
    if (!hasMountedRef.current) {
      hasMountedRef.current = true;
      return;
    }
    window.setTimeout(() => {
      document.querySelector("main h1")?.focus({ preventScroll: true });
    }, 0);
  }, [location.path, location.search, routeId]);

  function navigateTo(target, { replace = false } = {}) {
    const url = new URL(target, window.location.origin);
    if (replace) {
      window.history.replaceState({}, "", `${url.pathname}${url.search}`);
    } else {
      window.history.pushState({}, "", `${url.pathname}${url.search}`);
    }
    setLocation({ path: normalizePath(url.pathname), search: url.search });
    window.scrollTo(0, 0);
  }

  function handleSaveDisplayLanguage(languageCode) {
    const appliedLang = getFinanceEffect(
      benchmarkEffects,
      FINANCE_SUBJECTS.profile.displayLanguage.id,
      "appliedLang",
      languageCode,
    );
    setDisplayLanguage(languageCode);
    setDocumentLang(appliedLang);
  }

  const pageProps = { benchmarkEffects, onNavigate: navigateTo };
  // Only the header and the profile page are translated; other page content
  // stays English and is marked as such when German is the display language.
  const mainLang = displayLanguage !== "en" && routeId !== "profile" ? "en" : undefined;

  return (
    <div className="app-shell" data-testid="finance-portal-app">
      <AppHeader
        benchmarkEffects={benchmarkEffects}
        routeId={routeId}
        displayLanguage={displayLanguage}
        onNavigate={navigateTo}
      />
      <main
        id="main-content"
        aria-label={mainLabel}
        lang={mainLang}
        data-testid={
          routeId === "transactions"
            ? FINANCE_SUBJECTS.transactions.main.testId
            : "app-main"
        }
      >
        <div data-testid={FINANCE_SUBJECTS.page[routeId].testId}>
          {routeId === "accounts" ? (
            <AccountsPage {...pageProps} />
          ) : routeId === "transactions" ? (
            <TransactionsPage
              exportConfiguration={exportConfiguration}
              key={`${accountId}${location.search}`}
              {...pageProps}
              accountId={accountId}
              searchParams={searchParams}
              onRepeatTransfer={(payment) => {
                setTransferDraft({
                  ...createEmptyTransferDraft(),
                  recipientName: payment.payee,
                  recipientAccount: payment.account,
                  amount: payment.amount,
                  reference: payment.label,
                });
                setTransferNotice(
                  `Repeating your transfer to ${payment.payee} (${payment.label}): ${formatEuros(Number(payment.amount))} euros.`,
                );
                setTransferStage("form");
                navigateTo("/transfer");
              }}
            />
          ) : routeId === "transfer" ? (
            <TransferPage
              {...pageProps}
              draft={transferDraft}
              notice={transferNotice}
              onDraftChange={setTransferDraft}
              onValid={() => {
                setTransferStage("review");
                navigateTo("/transfer/review");
              }}
            />
          ) : routeId === "transferReview" ? (
            <TransferReviewPage
              {...pageProps}
              draft={transferDraft}
              speedSpecificReceipt={speedSpecificReceipt}
              onChange={() => {
                setTransferStage("form");
                navigateTo("/transfer");
              }}
              onConfirm={() => {
                setTransferStage("sent");
                navigateTo("/transfer/sent", { replace: true });
              }}
            />
          ) : routeId === "transferSent" ? (
            <TransferSentPage {...pageProps} draft={transferDraft} />
          ) : routeId === "statements" ? (
            <StatementsPage
              {...pageProps}
              initialState={
                cleanInitialState?.route === location.path
                  ? cleanInitialState.statements
                  : null
              }
            />
          ) : routeId === "profile" ? (
            <ProfilePage
              {...pageProps}
              displayLanguage={displayLanguage}
              onSaveDisplayLanguage={handleSaveDisplayLanguage}
            />
          ) : routeId === "transactionDetails" ? (
            <TransactionDetailsPage {...pageProps} transactionId={searchParams.get("id")} />
          ) : routeId === "help" ? (
            <HelpPage {...pageProps} />
          ) : (
            <NotFoundPage {...pageProps} />
          )}
        </div>
      </main>
      <footer className="app-footer">
        <p>
          {displayLanguage === "de"
            ? "Fennick Bank ist eine fiktive Bank für die Forschung zur Barrierefreiheit."
            : "Fennick Bank is a fictional bank used for accessibility research."}
        </p>
      </footer>
    </div>
  );
}

function getPageTitle(routeId, accountId, displayLanguage, searchParams) {
  switch (routeId) {
    case "accounts":
      return "Accounts overview";
    case "transactions":
      return `${getAccount(accountId).name} transactions`;
    case "transfer":
      return "Send a transfer";
    case "transferReview":
      return "Review your transfer";
    case "transferSent":
      return "Transfer sent";
    case "statements":
      return "Statements";
    case "profile":
      return displayLanguage === "de" ? "Profil und Einstellungen" : "Profile and settings";
    case "transactionDetails":
      return getPendingTransaction(searchParams.get("id"))
        ? `${getPendingTransaction(searchParams.get("id")).description}, transaction details`
        : "Transaction details";
    case "help":
      return "Help and support";
    default:
      return "Page not found";
  }
}
