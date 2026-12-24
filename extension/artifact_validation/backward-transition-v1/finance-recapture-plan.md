# Combined Finance Portal acquisition plan

Planning only. Await implementation review, committed source, contract preparation and separate capture authorization. Use a fresh extension package. Never overwrite release 1.0.1 or earlier cohorts.

## Eight independent runs

Use the existing synthetic Finance fixtures and browser actions. Start a fresh context per run. Each pair uses clean and exactly the named case's profile. The two clean controls are separate recordings, not additional cases or approved references.

| Scope | Runs | Path and evidence |
| --- | ---: | --- |
| fp-sem-071 | 2 | Fill the canonical 500.00 euro transfer, select Instant, review at FP-S004 and click Pay 500.50 euros. Record the speed, fee, actual Pay trigger and FP-S005 receipt. Only the title changes from `Instant transfer sent | Fennick Bank` to `Standard transfer sent | Fennick Bank`. |
| fp-sem-072 | 2 | Everyday transactions, Export options, click **Export as CSV**. Record both FP-S002 states and their edge. Only the h2 changes from `CSV export options` to `PDF export options`. |
| fp-sem-016 replacement | 2 | Repeat the original Standard workflow through Review and Pay 500.00 euros. Keep the isolated FP-S005 successful receipt, with unchanged amount, recipient, reference and h1. Only the seeded title reports failure. |
| Clean Standard control | 1 | Same transfer as fp-sem-071, but select Standard and record Review, Pay 500.00 euros and the receipt together. The old isolated fp-sem-016 capture does not establish this incoming action. |
| Clean PDF control | 1 | Use the same account, open the choices and click **Export as PDF**. Record both states and the PDF trigger. The form must match seeded CSV without another format cue. |

For fp-sem-072, distinguish `transactions-export-choices` from `transactions-export-configuration` by run-local state IDs, parent and recorded click, not route or FP-S002 alone. Require trigger text and accessible name **Export as CSV** on both CSV paths. Keep format out of destination labels, URLs and filename extensions except for the heading. Compare the clean PDF control with seeded CSV across DOM, accessibility and screenshot. Stop at configuration; test simulated output separately. Use the existing caret-preserving screenshot adapter for both states and the control, and check that screenshots do not change the DOM.

## Replacement and compatibility checks

- For the versioned fp-sem-016 contract, change the clean value at `testid:finance-document>head[0]>title[0]>#text[0]` from `Transfer sent | Fennick Bank` to `Standard transfer sent | Fennick Bank`. Keep `Transfer failed | Fennick Bank` seeded, the same mutation scope and all other isolation checks. Retain the historical pair and contract separately.
- The published Finance graphs contain 38 Transactions states across 17 cases, plus 14 such states in 10 reference runs. None selects an export format. Only seeded fp-sem-010 exposes the chooser via Show filters. Both original chooser DOMs match; retain its disclosure bindings and check the original fault. No export recapture or reference replacement is indicated. Only fp-sem-016 materializes the receipt, with no receipt references.
- Before formal capture, bind the reviewed commit, exact source, dependencies, build and runner identities. Prepare versioned contracts, graph requirements and inventories in the existing temporary cohort. Compare both source and destination for each backward pair. Verify recorded edges and candidate linkage separately from confirmation: candidate recovery alone does not establish that the judge sees the incoming action.
- Hash all runs and validate the pairs and controls before independent review. Preserve existing reference hashes, provenance and release membership. No activation or evaluation is implied.
