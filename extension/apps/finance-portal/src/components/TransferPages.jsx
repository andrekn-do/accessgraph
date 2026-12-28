import { useEffect, useRef, useState } from "react";
import { getFinanceEffect } from "../benchmark/effects.js";
import { FINANCE_SUBJECTS } from "../benchmark/subjects.js";
import { ACCOUNTS, TRANSFER_REFERENCE, formatEuros, getAccount } from "../data/fixtures.js";
import { AppLink } from "./AppLink.jsx";

const S = FINANCE_SUBJECTS.transfer;
const STEP_EUROS = 10;
const IBAN_PATTERN = "[A-Z]{2}[0-9]{2}[A-Z0-9 ]{11,30}";
const ACCOUNT_NUMBER_PATTERN = "[0-9]{8}";
const SPEEDS = {
  standard: "Standard (1-2 days)",
  instant: "Instant (0.50 euro fee)",
};

export function createEmptyTransferDraft() {
  return {
    fromAccount: "everyday",
    recipientName: "",
    recipientType: "domestic",
    recipientAccount: "",
    amount: "",
    currency: "EUR",
    speed: "standard",
    reference: "",
  };
}

function parseAmount(value) {
  const normalized = String(value).trim().replace(",", ".");
  if (!/^\d+(\.\d{1,2})?$/.test(normalized)) {
    return null;
  }
  return Number.parseFloat(normalized);
}

function isValidIban(value) {
  const compact = value.replace(/\s+/g, "").toUpperCase();
  if (!/^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/.test(compact)) {
    return false;
  }
  const rearranged = `${compact.slice(4)}${compact.slice(0, 4)}`;
  let remainder = 0;
  for (const char of rearranged) {
    const digits = /[A-Z]/.test(char) ? String(char.charCodeAt(0) - 55) : char;
    for (const digit of digits) {
      remainder = (remainder * 10 + Number(digit)) % 97;
    }
  }
  return remainder === 1;
}

function validateField(field, draft) {
  const account = getAccount(draft.fromAccount);
  if (field === "recipientName") {
    return draft.recipientName.trim() ? "" : "Enter the recipient name";
  }
  if (field === "recipientAccount") {
    const value = draft.recipientAccount.trim();
    if (draft.recipientType === "international") {
      if (!value) return "Enter the IBAN";
      return isValidIban(value) ? "" : "Enter a valid IBAN, for example DE89 3704 0044 0532 0130 00";
    }
    if (!value) return "Enter the account number";
    return /^\d{8}$/.test(value) ? "" : "Enter a valid account number with 8 digits";
  }
  if (field === "amount") {
    if (!draft.amount.trim()) return "Enter an amount";
    const amount = parseAmount(draft.amount);
    if (amount === null) return "Enter the amount as a number, for example 50.00";
    if (amount < 1) return "Amount must be at least 1.00 euro.";
    if (amount > account.balance) {
      return `Amount cannot be more than your available balance (${formatEuros(account.balance)} euros).`;
    }
  }
  return "";
}

const VALIDATED_FIELDS = ["recipientName", "recipientAccount", "amount"];
const FIELD_IDS = {
  recipientName: "recipient-name",
  recipientAccount: "recipient-account",
  amount: "amount",
};

export function TransferPage({ benchmarkEffects, draft, notice = "", onDraftChange, onValid }) {
  const [errors, setErrors] = useState({});
  const [submitted, setSubmitted] = useState(false);
  const summaryRef = useRef(null);
  const [focusSummary, setFocusSummary] = useState(0);
  const [amountStatus, setAmountStatus] = useState("");

  const effect = (subject, property, cleanValue) =>
    getFinanceEffect(benchmarkEffects, subject.id, property, cleanValue);

  useEffect(() => {
    if (focusSummary) {
      summaryRef.current?.focus();
    }
  }, [focusSummary]);

  const international = draft.recipientType === "international";
  const accountLabel = international
    ? effect(S.recipientAccount, "internationalLabel", "IBAN")
    : "Account number";
  const accountHint = international
    ? "Starts with a 2-letter country code, for example DE89 3704 0044 0532 0130 00"
    : "8 digits, for example 12345678";
  const stepDelta = effect(S.increaseAmount, "stepDelta", STEP_EUROS);

  function update(field, value) {
    const next = { ...draft, [field]: value };
    if (field === "recipientType") {
      next.recipientAccount = "";
    }
    onDraftChange(next);
    if (submitted && VALIDATED_FIELDS.includes(field)) {
      setErrors((current) => ({ ...current, [field]: validateField(field, next) }));
    }
    if (submitted && field === "fromAccount") {
      setErrors((current) => ({ ...current, amount: validateField("amount", next) }));
    }
  }

  function stepAmount(delta) {
    const current = parseAmount(draft.amount) ?? 0;
    const nextValue = Math.max(0, current + delta);
    update("amount", Number.isInteger(nextValue) ? String(nextValue) : nextValue.toFixed(2));
    // The stepper buttons keep focus, so the new value is announced in a status message.
    setAmountStatus(`Amount changed from ${formatEuros(current)} to ${formatEuros(nextValue)} euros.`);
  }

  function handleSubmit(event) {
    event.preventDefault();
    const nextErrors = {};
    for (const field of VALIDATED_FIELDS) {
      nextErrors[field] = validateField(field, draft);
    }
    setErrors(nextErrors);
    setSubmitted(true);
    if (VALIDATED_FIELDS.some((field) => nextErrors[field])) {
      setFocusSummary((count) => count + 1);
      return;
    }
    onValid();
  }

  function messageFor(field) {
    if (!errors[field]) return "";
    if (field === "amount") {
        return effect(S.amountValidation, "validationMessage", errors[field]);
    }
    return errors[field];
  }

  const errorFields = VALIDATED_FIELDS.filter((field) => errors[field]);
  const accountInvalid = Boolean(errors.recipientAccount);

  function describedBy(field, hintId) {
    return [hintId, errors[field] ? `${FIELD_IDS[field]}-error` : null].filter(Boolean).join(" ") || undefined;
  }

  return (
    <div className="page transfer-page">
      <h1 tabIndex={-1}>Send a transfer</h1>
      {notice ? (
        <p role="status" className="notice" data-testid="transfer-notice">{notice}</p>
      ) : null}

      {errorFields.length ? (
        <div
          className="error-summary"
          role="alert"
          aria-labelledby="error-summary-title"
          tabIndex={-1}
          ref={summaryRef}
          data-testid="error-summary"
        >
          <h2 id="error-summary-title">There is a problem</h2>
          <ul>
            {errorFields.map((field) => (
              <li key={field}>
                <a
                  href={
                    field === "recipientName"
                      ? effect(S.recipientNameSummaryLink, "href", "#recipient-name")
                      : `#${FIELD_IDS[field]}`
                  }
                  data-testid={`error-summary-${FIELD_IDS[field]}`}
                  onClick={(event) => {
                    const id = event.currentTarget.getAttribute("href").slice(1);
                    const target = document.getElementById(id);
                    if (target) {
                      event.preventDefault();
                      target.focus();
                    }
                  }}
                >
                  {messageFor(field)}
                </a>
              </li>
            ))}
          </ul>
        </div>
      ) : null}

      <form noValidate onSubmit={handleSubmit} data-testid="transfer-form">
        <div className="field">
          <label htmlFor="from-account">From account</label>
          <select
            id="from-account"
            value={draft.fromAccount}
            onChange={(event) => update("fromAccount", event.target.value)}
            data-testid="from-account"
          >
            {ACCOUNTS.map((account) => (
              <option key={account.id} value={account.id}>
                {account.name} ({formatEuros(account.balance)} euros available)
              </option>
            ))}
          </select>
        </div>

        <div className="field">
          <label htmlFor="recipient-name">Recipient name</label>
          {errors.recipientName ? (
            <p id="recipient-name-error" className="error-message" data-testid="recipient-name-error">
              <span className="visually-hidden">Error: </span>{messageFor("recipientName")}
            </p>
          ) : null}
          <input
            id="recipient-name"
            type="text"
            value={draft.recipientName}
            onChange={(event) => update("recipientName", event.target.value)}
            aria-invalid={errors.recipientName ? "true" : undefined}
            aria-describedby={describedBy("recipientName")}
            data-testid="recipient-name"
          />
        </div>

        <fieldset className="field radios">
          <legend>Recipient type</legend>
          {[
            ["domestic", "Domestic"],
            ["international", "International"],
          ].map(([value, label]) => (
            <label key={value}>
              <input
                type="radio"
                name="recipient-type"
                value={value}
                checked={draft.recipientType === value}
                onChange={() => update("recipientType", value)}
                data-testid={`recipient-type-${value}`}
              />
              {label}
            </label>
          ))}
        </fieldset>

        <div className="field">
          <label htmlFor="recipient-account" data-testid="recipient-account-label">{accountLabel}</label>
          <p id="recipient-account-hint" className="hint" data-testid="recipient-account-hint">{accountHint}</p>
          {accountInvalid ? (
            <p id="recipient-account-error" className="error-message" data-testid="recipient-account-error">
              <span className="visually-hidden">Error: </span>{messageFor("recipientAccount")}
            </p>
          ) : null}
          <input
            id="recipient-account"
            type="text"
            inputMode={international ? "text" : "numeric"}
            pattern={international ? IBAN_PATTERN : ACCOUNT_NUMBER_PATTERN}
            autoComplete="off"
            spellCheck={false}
            value={draft.recipientAccount}
            onChange={(event) => update("recipientAccount", event.target.value)}
            aria-invalid={accountInvalid ? "true" : undefined}
            aria-describedby={describedBy("recipientAccount", "recipient-account-hint")}
            data-testid={S.recipientAccount.testId}
          />
        </div>

        <div className="field amount-field">
          <label htmlFor="amount">Amount</label>
          <p id="amount-hint" className="hint">In euros, up to your available balance</p>
          {errors.amount ? (
            <p id="amount-error" className="error-message" data-testid="amount-error">
              <span className="visually-hidden">Error: </span>{messageFor("amount")}
            </p>
          ) : null}
          <div className="amount-row">
            <input
              id="amount"
              type="number"
              min="1"
              max={getAccount(draft.fromAccount).balance}
              step="0.01"
              inputMode="decimal"
              autoComplete={effect(S.amount, "autocomplete", "transaction-amount")}
              value={draft.amount}
              onChange={(event) => update("amount", event.target.value)}
              aria-invalid={errors.amount ? "true" : undefined}
              aria-describedby={describedBy("amount", "amount-hint")}
              data-testid={S.amount.testId}
            />
            <label htmlFor="currency" className="currency-label">Currency</label>
            <select
              id="currency"
              autoComplete="transaction-currency"
              value={draft.currency}
              onChange={(event) => update("currency", event.target.value)}
              data-testid="currency"
            >
              <option value="EUR">EUR (euro)</option>
            </select>
          </div>
          <div className="stepper">
            <button type="button" onClick={() => stepAmount(-STEP_EUROS)} data-testid="decrease-amount">
              Decrease amount by 10 euros
            </button>
            <button type="button" onClick={() => stepAmount(stepDelta)} data-testid={S.increaseAmount.testId}>
              Increase amount by 10 euros
            </button>
          </div>
          <p role="status" className="hint" data-testid="amount-status">{amountStatus}</p>
        </div>

        <fieldset className="field radios">
          <legend data-testid={S.speedLegend.testId}>
            {effect(S.speedLegend, "text", "Transfer speed")}
          </legend>
          {Object.entries(SPEEDS).map(([value, label]) => (
            <label key={value}>
              <input
                type="radio"
                name="transfer-speed"
                value={value}
                checked={draft.speed === value}
                onChange={() => update("speed", value)}
                data-testid={`speed-${value}`}
              />
              {label}
            </label>
          ))}
        </fieldset>

        <div className="field">
          <label htmlFor="payment-reference">Payment reference (optional)</label>
          <input
            id="payment-reference"
            type="text"
            value={draft.reference}
            onChange={(event) => update("reference", event.target.value)}
            data-testid="payment-reference"
          />
        </div>

        <button type="submit" className="primary" data-testid="review-transfer">Review transfer</button>
      </form>
    </div>
  );
}

export function TransferReviewPage({ benchmarkEffects, draft, onChange, onConfirm, speedSpecificReceipt = false }) {
  const amountText = `${formatEuros(parseAmount(draft.amount) ?? 0)} euros`;
  const totalText = `${formatEuros((parseAmount(draft.amount) ?? 0) + (draft.speed === "instant" ? 0.5 : 0))} euros`;
  // With the speed-specific receipt feature (one case, seeded and clean), the Pay button of an Instant transfer names the speed.
  const payLabel = speedSpecificReceipt && draft.speed === "instant"
    ? "Send instant transfer"
    : getFinanceEffect(benchmarkEffects, S.payButton.id, "text", `Pay ${totalText}`);
  const international = draft.recipientType === "international";

  return (
    <div className="page transfer-review-page">
      <h1 tabIndex={-1}>Review your transfer</h1>
      <p>Check the details before you pay. Nothing has been sent yet.</p>
      <dl className="summary" data-testid="transfer-summary">
        <div><dt>From</dt><dd data-testid="summary-from">{getAccount(draft.fromAccount).name}</dd></div>
        <div><dt>Recipient</dt><dd data-testid="summary-recipient">{draft.recipientName}</dd></div>
        <div>
          <dt>{international ? "IBAN" : "Account number"}</dt>
          <dd data-testid="summary-account">{draft.recipientAccount}</dd>
        </div>
        <div><dt>Amount</dt><dd data-testid="summary-amount">{amountText}</dd></div>
        <div><dt>Transfer speed</dt><dd data-testid="summary-speed">{SPEEDS[draft.speed]}</dd></div>
        {draft.reference ? (
          <div><dt>Payment reference</dt><dd>{draft.reference}</dd></div>
        ) : null}
      </dl>
      <div className="actions">
        <p className="total" data-testid="total-to-pay">
          Total to pay: {totalText}
          {draft.speed === "instant" ? " (including the 0.50 euro instant fee)" : ""}
        </p>
        <button type="button" className="primary" onClick={onConfirm} data-testid={S.payButton.testId}>
          {payLabel}
        </button>
        <button type="button" onClick={onChange} data-testid="change-transfer">Change details</button>
      </div>
    </div>
  );
}

export function TransferSentPage({ onNavigate, draft }) {
  const amountText = `${formatEuros(parseAmount(draft.amount) ?? 0)} euros`;
  return (
    <div className="page transfer-sent-page">
      <h1 tabIndex={-1}>Transfer sent</h1>
      <div className="success-panel" data-testid="transfer-sent-panel">
        <p data-testid="sent-message">{amountText} sent to {draft.recipientName}.</p>
        <p>
          Reference number <strong data-testid="sent-reference">{TRANSFER_REFERENCE}</strong>
        </p>
      </div>
      <p>
        <AppLink to="/accounts" onNavigate={onNavigate} data-testid="back-to-accounts">
          Back to accounts overview
        </AppLink>
      </p>
    </div>
  );
}
