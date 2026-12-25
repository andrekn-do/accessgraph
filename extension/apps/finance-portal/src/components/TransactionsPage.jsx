import { useEffect, useRef, useState } from "react";
import { getFinanceEffect } from "../benchmark/effects.js";
import { FINANCE_SUBJECTS } from "../benchmark/subjects.js";
import {
  ACCOUNTS,
  COMPLETED_TRANSACTIONS,
  FAILED_TRANSACTIONS,
  PENDING_TRANSACTIONS,
  REGULAR_PAYMENTS,
  getRegularPayment,
  SIMULATED_LOAD_MS,
  TRANSACTIONS_PER_PAGE,
  formatDate,
  formatEuros,
  formatSignedAmount,
  getAccount,
} from "../data/fixtures.js";
import { AppLink } from "./AppLink.jsx";

const S = FINANCE_SUBJECTS.transactions;
const DEFAULT_SORT = { key: "date", direction: "descending" };
const CATEGORIES = ["Eating out", "Entertainment", "Groceries", "Health", "Housing", "Income", "Savings", "Shopping", "Transfer", "Transport", "Travel", "Utilities"];

function sortRows(rows, sort) {
  const factor = sort.direction === "ascending" ? 1 : -1;
  return [...rows].sort((a, b) => {
    const left = sort.key === "amount" ? a.amount : a.date;
    const right = sort.key === "amount" ? b.amount : b.date;
    if (left === right) {
      return a.id < b.id ? factor : -factor;
    }
    return left < right ? -factor : factor;
  });
}

export function TransactionsPage({ benchmarkEffects, exportConfiguration, onNavigate, onRepeatTransfer, accountId, searchParams }) {
  const account = getAccount(accountId);
  const allRows = COMPLETED_TRANSACTIONS[accountId];
  const pageCount = Math.max(1, Math.ceil(allRows.length / TRANSACTIONS_PER_PAGE));
  const requestedPage = Number.parseInt(searchParams.get("page") ?? "1", 10);
  const page = Number.isInteger(requestedPage) && requestedPage >= 1 && requestedPage <= pageCount ? requestedPage : 1;

  const [loading, setLoading] = useState(true);
  const [sort, setSort] = useState(DEFAULT_SORT);
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [exportOpen, setExportOpen] = useState(false);
  const [filterDraft, setFilterDraft] = useState({ from: "", to: "", category: "" });
  const [filters, setFilters] = useState({ from: "", to: "", category: "" });
  const [queryDraft, setQueryDraft] = useState("");
  const [query, setQuery] = useState("");
  const [exportStatus, setExportStatus] = useState("");
  const [exportFormat, setExportFormat] = useState(null);
  const formatButtons = useRef({});
  const previousFormat = useRef(null);
  const [filterStatus, setFilterStatus] = useState("");

  const effect = (subject, property, cleanValue) =>
    getFinanceEffect(benchmarkEffects, subject.id, property, cleanValue);

  useEffect(() => {
    const timer = window.setTimeout(() => setLoading(false), SIMULATED_LOAD_MS);
    return () => window.clearTimeout(timer);
  }, []);

  const filteredRows = allRows.filter(
    (row) =>
      (!filters.category || row.category === filters.category) &&
      (!filters.from || row.date >= filters.from) &&
      (!filters.to || row.date <= filters.to),
  );
  const sortedRows = sortRows(filteredRows, sort);
  const pageRows = sortedRows.slice((page - 1) * TRANSACTIONS_PER_PAGE, page * TRANSACTIONS_PER_PAGE);
  const firstShown = filteredRows.length ? (page - 1) * TRANSACTIONS_PER_PAGE + 1 : 0;
  const lastShown = (page - 1) * TRANSACTIONS_PER_PAGE + pageRows.length;

  // Row header used by each Amount cell, by row position. Clean: the row's own header.
  const amountRowHeaderSource = effect(S.amountCells, "rowHeaderSource", "currentRow");
  const isDefaultSort = sort.key === DEFAULT_SORT.key && sort.direction === DEFAULT_SORT.direction;
  const amountRowHeaders =
    amountRowHeaderSource === "previousOrder" && !isDefaultSort
      ? sortRows(pageRows, DEFAULT_SORT).map((row) => `row-${row.id}`)
      : pageRows.map((row) => `row-${row.id}`);
  const amountColumnHeader = effect(S.amountCells, "columnHeaderId", "col-amount");
  const busy = loading || effect(S.loadingRegion, "ariaBusyAfterLoad", false);
  const filtersPanelTarget = effect(S.showFilters, "controlsPanel", "filters-panel");
  const panelOpen = {
    "filters-panel": filtersPanelTarget === "filters-panel" ? filtersOpen : false,
    "export-panel": exportOpen || (filtersPanelTarget === "export-panel" && filtersOpen),
  };
  const searchMatches = query
    ? allRows.filter((row) => row.description.toLowerCase().includes(query.toLowerCase()))
    : [];
  const resultsHeadingClean = `${searchMatches.length} ${searchMatches.length === 1 ? "transaction" : "transactions"} found`;

  useEffect(() => {
    if (!exportFormat && previousFormat.current) {
      formatButtons.current[previousFormat.current]?.focus();
    }
    previousFormat.current = exportFormat;
  }, [exportFormat]);

  function prepareExport(event) {
    event.preventDefault();
    const filename = event.currentTarget.elements.filename.value.trim();
    setExportStatus(`${exportFormat} export prepared. ${filename}.${exportFormat.toLowerCase()}`);
    setExportFormat(null);
  }

  function chooseExportFormat(format) {
    if (!exportConfiguration) {
      setExportStatus(`${format} export prepared.`);
      return;
    }
    setExportStatus("");
    setExportFormat(format);
  }

  function ariaSortFor(key) {
    if (sort.key !== key) {
      return undefined;
    }
    if (key === "date") {
      return effect(S.dateHeader, "ariaSort", sort.direction);
    }
    return sort.direction;
  }

  function countFor(nextFilters) {
    return allRows.filter(
      (row) =>
        (!nextFilters.category || row.category === nextFilters.category) &&
        (!nextFilters.from || row.date >= nextFilters.from) &&
        (!nextFilters.to || row.date <= nextFilters.to),
    ).length;
  }

  function applyFilters() {
    setFilters(filterDraft);
    setFilterStatus(`Filters applied. Showing ${countFor(filterDraft)} transactions.`);
  }

  function resetFilters() {
    // Reset clears the search and every filter. Clean behavior keeps nothing.
    const keepsCategory = effect(S.resetFilters, "keepsCategory", false);
    const next = { from: "", to: "", category: keepsCategory ? filters.category : "" };
    setQuery("");
    setQueryDraft("");
    setFilterDraft(next);
    setFilters(next);
    setFilterStatus(`Filters reset. Showing ${countFor(next)} transactions.`);
  }

  function toggleSort(key) {
    setSort((current) =>
      current.key === key
        ? { key, direction: current.direction === "ascending" ? "descending" : "ascending" }
        : { key, direction: key === "date" ? "descending" : "ascending" },
    );
  }

  // Page exposed as current in the pagination. Clean: the page being shown.
  const currentPageMarked =
    effect(S.pagination, "currentPageSource", "shownPage") === "firstPage" ? 1 : page;

  function pageHref(pageNumber) {
    return `/transactions?account=${accountId}&page=${pageNumber}`;
  }

  return (
    <div className="page transactions-page">
      <nav aria-label="Breadcrumb" className="breadcrumb" data-testid="breadcrumb">
        <ol>
          <li>
            <AppLink
              to="/accounts"
              activationTarget={effect(S.breadcrumbAccounts, "activationTarget", "/accounts")}
              onNavigate={onNavigate}
              data-testid={S.breadcrumbAccounts.testId}
            >
              Accounts
            </AppLink>
          </li>
          <li><span aria-current="page">Transactions</span></li>
        </ol>
      </nav>

      <h1 tabIndex={-1}>{account.name} transactions</h1>

      <div className="toolbar">
        <label htmlFor="account-select">Account</label>
        <select
          id="account-select"
          value={accountId}
          onChange={(event) => onNavigate(`/transactions?account=${event.target.value}`)}
          data-testid="account-select"
        >
          {ACCOUNTS.map((item) => (
            <option key={item.id} value={item.id}>{item.name}</option>
          ))}
        </select>
      </div>

      <form
        role="search"
        className="search-form"
        onSubmit={(event) => {
          event.preventDefault();
          setQuery(queryDraft.trim());
        }}
        data-testid="transaction-search"
      >
        <label htmlFor="transaction-search-input" data-testid="transaction-search-label">
          {effect(S.searchInput, "labelText", "Search transactions")}
        </label>
        <input
          id="transaction-search-input"
          type="search"
          value={queryDraft}
          onChange={(event) => setQueryDraft(event.target.value)}
          data-testid="transaction-search-input"
        />
        <button type="submit" data-testid="transaction-search-submit">Search</button>
      </form>

      {query ? (
        <section aria-labelledby="search-results-heading" className="search-results" data-testid="search-results">
          <h2 id="search-results-heading" data-testid={S.searchResultsHeading.testId}>
            {effect(S.searchResultsHeading, "text", resultsHeadingClean)}
          </h2>
          {searchMatches.length ? (
            <table className="simple-table" data-testid="search-results-table">
              <caption className="visually-hidden">Transactions matching {query}</caption>
              <thead>
                <tr>
                  <th scope="col">Date</th>
                  <th scope="col">Description</th>
                  <th scope="col">Amount</th>
                </tr>
              </thead>
              <tbody>
                {searchMatches.map((row) => (
                  <tr key={row.id}>
                    <td>{formatDate(row.date)}</td>
                    <td>{row.description}</td>
                    <td className="amount">{formatSignedAmount(row.amount)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : null}
        </section>
      ) : null}

      <div className="disclosures">
        <button
          type="button"
          aria-expanded={filtersOpen}
          aria-controls={filtersPanelTarget}
          onClick={() => setFiltersOpen((open) => !open)}
          data-testid={S.showFilters.testId}
        >
          Show filters
        </button>
        <button
          type="button"
          aria-expanded={exportOpen}
          aria-controls="export-panel"
          onClick={() => {
            setExportOpen((open) => !open);
            setExportFormat(null);
          }}
          data-testid="export-options"
        >
          Export options
        </button>
      </div>

      <div id="filters-panel" className="panel" hidden={!panelOpen["filters-panel"]} data-testid="filters-panel">
        <h2>Filters</h2>
        <div className="field">
          <label htmlFor="filter-from">From date</label>
          <input id="filter-from" type="date" value={filterDraft.from}
            onChange={(event) => setFilterDraft({ ...filterDraft, from: event.target.value })} />
        </div>
        <div className="field">
          <label htmlFor="filter-to">To date</label>
          <input id="filter-to" type="date" value={filterDraft.to}
            onChange={(event) => setFilterDraft({ ...filterDraft, to: event.target.value })} />
        </div>
        <div className="field">
          <label htmlFor="filter-category">Category</label>
          <select id="filter-category" value={filterDraft.category}
            onChange={(event) => setFilterDraft({ ...filterDraft, category: event.target.value })}>
            <option value="">All categories</option>
            {CATEGORIES.map((category) => (
              <option key={category} value={category}>{category}</option>
            ))}
          </select>
        </div>
        <button type="button" onClick={applyFilters} data-testid="apply-filters">Apply filters</button>
        <button type="button" onClick={resetFilters} data-testid={S.resetFilters.testId}>Reset filters</button>
        <p role="status" data-testid="filter-status">{filterStatus}</p>
      </div>

      <div id="export-panel" className="panel" hidden={!panelOpen["export-panel"]} data-testid="export-panel">
        {exportFormat ? (
          <form onSubmit={prepareExport}>
            <h2 id="export-configuration-heading" data-testid={S.exportHeading.testId}>
              {exportFormat === "CSV"
                ? effect(S.exportHeading, "text", "CSV export options")
                : "PDF export options"}
            </h2>
            <div className="field">
              <label htmlFor="export-filename">Filename</label>
              <input
                id="export-filename"
                name="filename"
                autoFocus
                required
                defaultValue="transactions"
                pattern={String.raw`(?=.*\S)[^.\/\\]+`}
                aria-describedby="filename-hint"
              />
              <p id="filename-hint">Enter a filename without a file extension or path.</p>
            </div>
            <button type="button" onClick={() => setExportFormat(null)}>Back</button>
            <button type="submit">Prepare export</button>
          </form>
        ) : (
          <>
            <h2>Export options</h2>
            <p>Export the completed transactions of the {account.name.toLowerCase()}.</p>
            {["CSV", "PDF"].map((format) => (
              <button
                key={format}
                type="button"
                ref={(button) => { formatButtons.current[format] = button; }}
                onClick={() => chooseExportFormat(format)}
              >
                Export as {format}
              </button>
            ))}
            <p role="status">{exportStatus}</p>
          </>
        )}
      </div>

      {PENDING_TRANSACTIONS[accountId].length ? (
        <section aria-labelledby="pending-heading" data-testid="pending-section">
          <h2 id="pending-heading">Pending transactions</h2>
          <ul className="status-list">
            {PENDING_TRANSACTIONS[accountId].map((row) => (
              <li key={row.id}>
                <img src="/images/status-pending.svg" alt="Pending" width="20" height="20" />
                <span id={`pending-${row.id}`}>
                  <span>{formatDate(row.date)}</span> <span>{row.description}</span>{" "}
                  <span className="amount">{formatSignedAmount(row.amount)}</span>
                </span>
                <AppLink
                  to={`/transaction-details?id=${row.id}`}
                  activationTarget={
                    row.id === "p02"
                      ? effect(S.coffeeCornerDetails, "activationTarget", `/transaction-details?id=${row.id}`)
                      : `/transaction-details?id=${row.id}`
                  }
                  onNavigate={onNavigate}
                  aria-describedby={`pending-${row.id}`}
                  data-testid={`details-${row.id}`}
                >
                  View details
                </AppLink>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      {FAILED_TRANSACTIONS[accountId].length ? (
        <section aria-labelledby="failed-heading" data-testid="failed-section">
          <h2 id="failed-heading">Failed transactions</h2>
          <ul className="status-list">
            {FAILED_TRANSACTIONS[accountId].map((row) => (
              <li key={row.id} className="failed-row" data-testid="failed-transaction">
                <img
                  src="/images/status-failed.svg"
                  alt={effect(S.failedIcon, "alt", "Failed")}
                  width="20"
                  height="20"
                  data-testid={S.failedIcon.testId}
                />
                <span>{formatDate(row.date)}</span> <span>{row.description}</span>{" "}
                <span className="amount">{formatSignedAmount(row.amount)}</span>
                <p className="status-note">Payment failed. No money left your account.</p>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      {accountId === "everyday" ? (
        <section aria-labelledby="regular-heading" data-testid="regular-payments">
          <h2 id="regular-heading">Regular payments</h2>
          <ul className="status-list">
            {REGULAR_PAYMENTS.map((payment) => (
              <li key={payment.id}>
                <span id={`regular-${payment.id}`}>
                  {payment.label}: {payment.payee}, {formatEuros(Number(payment.amount))} euros
                </span>
                <button
                  type="button"
                  aria-describedby={`regular-${payment.id}`}
                  onClick={() =>
                    onRepeatTransfer(
                      getRegularPayment(
                        payment.id === "rent"
                          ? effect(S.repeatRent, "repeatedPayment", payment.id)
                          : payment.id,
                      ),
                    )
                  }
                  data-testid={`repeat-${payment.id}`}
                >
                  Repeat this transfer
                </button>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      <section
        aria-labelledby="completed-heading"
        aria-busy={busy ? "true" : "false"}
        data-testid={S.loadingRegion.testId}
      >
        <h2 id="completed-heading" data-testid={S.completedHeading.testId}>
          {effect(S.completedHeading, "text", "Completed transactions")}
        </h2>
        {loading ? (
          <p className="loading" data-testid="transactions-loading">Loading transactions…</p>
        ) : (
          <>
            <table className="transactions-table" data-testid={S.table.testId}>
              <caption>
                {account.name}, completed transactions {firstShown} to {lastShown} of {filteredRows.length}
              </caption>
              <thead>
                <tr>
                  <th id="col-date" scope="col" aria-sort={ariaSortFor("date")} data-testid={S.dateHeader.testId}>
                    <button type="button" className="sort-button" onClick={() => toggleSort("date")} data-testid="sort-date">
                      Date
                      <span aria-hidden="true" className="sort-arrow">
                        {sort.key === "date" ? (sort.direction === "descending" ? " ▼" : " ▲") : ""}
                      </span>
                    </button>
                  </th>
                  <th id="col-description" scope="col">Description</th>
                  <th id="col-category" scope="col">Category</th>
                  <th id="col-amount" scope="col" aria-sort={ariaSortFor("amount")} data-testid="column-amount">
                    <button type="button" className="sort-button" onClick={() => toggleSort("amount")} data-testid="sort-amount">
                      Amount
                      <span aria-hidden="true" className="sort-arrow">
                        {sort.key === "amount" ? (sort.direction === "descending" ? " ▼" : " ▲") : ""}
                      </span>
                    </button>
                  </th>
                  <th id="col-status" scope="col">Status</th>
                </tr>
              </thead>
              <tbody>
                {pageRows.map((row, index) => (
                  <tr key={row.id} data-testid={`transaction-row-${row.id}`}>
                    <td headers={`row-${row.id} col-date`}>{formatDate(row.date)}</td>
                    <th id={`row-${row.id}`} scope="row">{row.description}</th>
                    <td headers={`row-${row.id} col-category`}>{row.category}</td>
                    <td
                      className="amount"
                      headers={`${amountRowHeaders[index]} ${amountColumnHeader}`}
                      data-testid={`amount-${row.id}`}
                    >
                      {formatSignedAmount(row.amount)}
                    </td>
                    <td headers={`row-${row.id} col-status`}>Completed</td>
                  </tr>
                ))}
              </tbody>
            </table>
            <p data-testid="transactions-range">
              Showing transactions {firstShown} to {lastShown} of {filteredRows.length}
            </p>
            {pageCount > 1 ? (
              <nav
                aria-label={effect(S.pagination, "accessibleName", "Pagination")}
                className="pagination"
                data-testid={S.pagination.testId}
              >
                <ul>
                  {Array.from({ length: pageCount }, (_, index) => index + 1).map((pageNumber) => (
                    <li key={pageNumber}>
                      <AppLink
                        to={pageHref(pageNumber)}
                        activationTarget={
                          pageNumber === 3
                            ? effect(S.pageThreeLink, "activationTarget", pageHref(3))
                            : pageHref(pageNumber)
                        }
                        onNavigate={onNavigate}
                        aria-current={pageNumber === currentPageMarked ? "page" : undefined}
                        data-testid={`pagination-page-${pageNumber}`}
                      >
                        Page {pageNumber}
                      </AppLink>
                    </li>
                  ))}
                </ul>
              </nav>
            ) : null}
          </>
        )}
      </section>
      <p className="balance-note">
        Available balance: {formatEuros(account.balance)} euros
      </p>
    </div>
  );
}
