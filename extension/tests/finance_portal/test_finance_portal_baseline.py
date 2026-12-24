"""Clean Finance Portal baseline: routes, titles, landmarks and profile scaffolding."""
from __future__ import annotations

import csv
import json
import re

from extension.scripts.finance_portal.runner import FINANCE_PROFILE_GLOBAL, open_finance_run
from extension.tests.finance_portal.helpers import (
  APP_DIR,
  CLEAN,
  REGISTRY,
  TRACKER,
  read_app_source,
  run_async,
)
from src.analysis.evaluation.benchmark_registry import load_benchmark_registry

ROUTES = (
  ("accounts", "/accounts", "Accounts overview", "Accounts overview | Fennick Bank"),
  ("transactions", "/transactions", "Everyday account transactions", "Everyday account transactions | Fennick Bank"),
  ("transfer", "/transfer", "Send a transfer", "Send a transfer | Fennick Bank"),
  ("transfer-review", "/transfer/review", "Review your transfer", "Review your transfer | Fennick Bank"),
  ("transfer-sent", "/transfer/sent", "Transfer sent", "Standard transfer sent | Fennick Bank"),
  ("statements", "/statements", "Statements", "Statements | Fennick Bank"),
  ("profile", "/profile", "Profile and settings", "Profile and settings | Fennick Bank"),
  ("help", "/help", "Help and support", "Help and support | Fennick Bank"),
  ("not-found", "/no-such-page", "Page not found", "Page not found | Fennick Bank"),
)


def test_profiles_are_single_seed_and_not_leaked_into_markup():
  profiles = read_app_source("benchmark/profiles.js")
  assert f'"{FINANCE_PROFILE_GLOBAL}"' in profiles
  assert '"finance-portal-clean"' in profiles
  assert "Object.freeze([seedId])" in profiles
  for path in (APP_DIR / "src" / "components").glob("*.jsx"):
    source = path.read_text(encoding="utf-8")
    assert not re.search(r"fp-sem-\d+|finance-portal-fp", source), path.name
  assert "fp-sem" not in (APP_DIR / "src" / "App.jsx").read_text(encoding="utf-8")


def test_seed_catalogue_registry_and_tracker_agree():
  seeds = sorted(re.findall(r'"(fp-sem-\d{3})"', read_app_source("benchmark/seeds.js")))
  assert len(seeds) == len(set(seeds))
  registry = load_benchmark_registry(REGISTRY)
  variants = {variant["variant_id"]: variant for variant in registry["variants"]}
  configurations = {item["configuration_id"]: item["seed_ids"] for item in registry["seeded_configurations"]}
  with TRACKER.open(encoding="utf-8", newline="") as handle:
    rows = [row for row in csv.DictReader(handle) if row["app"] == "finance-portal"]
  implemented = sorted(row["case_id"] for row in rows if row["status"] == "implemented")
  assert seeds == sorted(variants) == implemented
  for case_id, variant in variants.items():
    row = next(row for row in rows if row["case_id"] == case_id)
    assert variant["candidate_type"] == row["violation_type"]
    assert variant["app"] == "finance-portal"
    assert configurations[f"finance-portal-{case_id}"] == [case_id]
    graph = "graph-context: required" in row["notes"]
    assert variant["graph_context_needed"] == ("required" if graph else "not_required")
  for row in rows:
    if row["status"] == "planned":
      assert "dropped:" in row["notes"]


def test_clean_routes_have_specific_titles_and_semantics(finance_spa, finance_browser):
  async def verify():
    _, browser = finance_browser
    for state, path, heading, title in ROUTES:
      async with open_finance_run(
        browser, base_url=finance_spa.base_url, profile=CLEAN, target_state=state
      ) as run:
        page = run.page
        assert page.url.split("?")[0].endswith(path)
        assert await page.title() == title
        assert await page.locator("html").get_attribute("lang") == "en"
        assert (await page.locator("main h1").inner_text()).strip() == heading
        assert await page.get_by_role("navigation", name="Main", exact=True).count() == 1
        assert await page.locator("main").count() == 1
        html = await page.content()
        assert "fp-sem" not in html and "finance-portal-clean" not in html
        assert await page.evaluate(f"window[{json.dumps(FINANCE_PROFILE_GLOBAL)}]") == CLEAN

  run_async(finance_browser, verify())


def test_clean_transactions_load_sort_and_paginate(finance_spa, finance_browser):
  async def verify():
    _, browser = finance_browser
    async with open_finance_run(
      browser, base_url=finance_spa.base_url, profile=CLEAN, target_state="transactions"
    ) as run:
      page = run.page
      region = page.get_by_test_id("transactions-region")
      assert await region.get_attribute("aria-busy") == "false"
      assert await page.get_by_role("main", name="Transactions").count() == 1
      assert await page.get_by_test_id("column-date").get_attribute("aria-sort") == "descending"
      assert await page.locator('[data-testid="transactions-table"] tbody tr').count() == 10
      assert await page.get_by_test_id("pagination-page-1").get_attribute("aria-current") == "page"
      await page.get_by_test_id("sort-amount").click()
      assert await page.get_by_test_id("column-amount").get_attribute("aria-sort") == "ascending"
      first_amount = page.locator('[data-testid="transactions-table"] tbody tr').first.locator("td.amount")
      assert await first_amount.inner_text() == "-820.00"
      assert await first_amount.get_attribute("headers") == "row-e22 col-amount"
      await page.get_by_test_id("pagination-page-3").click()
      await page.wait_for_url("**/transactions?account=everyday&page=3")
      await page.locator('[data-testid="transactions-table"] tbody tr').first.wait_for()
      assert await page.get_by_test_id("transactions-range").inner_text() == (
        "Showing transactions 21 to 30 of 30"
      )

  run_async(finance_browser, verify())
