import {
  FINANCE_BENCHMARK_SEEDS,
  FINANCE_BENCHMARK_SEED_IDS,
  resolveFinanceSeedIds,
} from "./seeds.js";

export const FINANCE_PROFILE_GLOBAL = "__ACCESSGRAPH_FINANCE_PORTAL_PROFILE__";
export const FINANCE_CLEAN_PROFILE = "finance-portal-clean";
export const INSTANT_RECEIPT_CLEAN_PROFILE = "finance-portal-fp-sem-071-clean";
const INSTANT_RECEIPT_PROFILE = `finance-portal-${FINANCE_BENCHMARK_SEEDS.instantTransferSentTitleStandard}`;
export const EXPORT_CONFIGURATION_CLEAN_PROFILE = "finance-portal-fp-sem-072-clean";
const EXPORT_CONFIGURATION_PROFILE = `finance-portal-${FINANCE_BENCHMARK_SEEDS.csvExportHeadingPdf}`;

// Clean twins share their case's feature, but never activate its seed.
export function getFinanceCaseFeatures(profileId = getConfiguredFinanceProfileId()) {
  return Object.freeze({
    speedSpecificReceipt: profileId === INSTANT_RECEIPT_CLEAN_PROFILE || profileId === INSTANT_RECEIPT_PROFILE,
    exportConfiguration: profileId === EXPORT_CONFIGURATION_CLEAN_PROFILE || profileId === EXPORT_CONFIGURATION_PROFILE,
  });
}

export const FINANCE_PROFILES = Object.freeze({
  [FINANCE_CLEAN_PROFILE]: Object.freeze([]),
  [INSTANT_RECEIPT_CLEAN_PROFILE]: Object.freeze([]),
  [EXPORT_CONFIGURATION_CLEAN_PROFILE]: Object.freeze([]),
  ...Object.fromEntries(
    Object.values(FINANCE_BENCHMARK_SEEDS).map((seedId) => [
      `finance-portal-${seedId}`,
      Object.freeze([seedId]),
    ]),
  ),
});

export function resolveFinanceProfile(
  profileId = getConfiguredFinanceProfileId(),
  profiles = FINANCE_PROFILES,
  knownSeedIds = FINANCE_BENCHMARK_SEED_IDS,
) {
  if (profileId === null || profileId === undefined || profileId === "") {
    return Object.freeze([]);
  }

  if (
    typeof profileId !== "string" ||
    !Object.prototype.hasOwnProperty.call(profiles, profileId)
  ) {
    throw new Error(`Unknown Finance benchmark profile: ${String(profileId)}`);
  }

  return resolveFinanceSeedIds(profiles[profileId], knownSeedIds);
}

export function getConfiguredFinanceProfileId() {
  if (
    typeof window === "undefined" ||
    typeof window[FINANCE_PROFILE_GLOBAL] !== "string"
  ) {
    return "";
  }

  return window[FINANCE_PROFILE_GLOBAL];
}
