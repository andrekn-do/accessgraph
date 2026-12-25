# Finance increment: independent technical review

**Ready for selective local publication review.** Prepared outside Git; not activated, approved for release or model-confirmed. See evaluation-handoff.json for the exact commit, tree, freeze and inventory digests. The original acquisition record remains a point-in-time record, not a later validation judgment.

## Evidence review

All 767 indexed files matched, with no extras other than the inventory itself. All 38 run inventories verified. Thirty retained runs (26 case runs, two references and two controls) matched the published originals byte for byte including provenance. The eight additions used one committed Finance application tree, lockfile, dependency inventory, build output, browser and runtime. Of 45 raw application files, 11 matched Git literally and 34 differed only by CRLF. This verifies recorded bytes against the installed build, not a second reproducible build. Preserve the plan's raw digest pins. The existing destination references for cp-sem-066 pass technically; this does not confer approval.

The 16 contracts passed; the three Finance pairs have the following interpretation:

- fp-sem-016: isolated receipt state_0000. Standard transfer sent versus Transfer failed, both with the bank suffix. The visible successful receipt, recipient, amount and reference contradict the seeded document title. Against the historical contract only the clean title and review metadata changed. Historical DOM comparison found the new build script filename on both sides and the updated clean title, no seeded title change. Both old accessibility snapshots and decoded screenshot pixels match their replacements.
- fp-sem-071: state_0000 Review FP-S004 to state_0001 Sent FP-S005. Instant, EUR 500.00 plus EUR 0.50 fee, actual Pay 500.50 euros click. Only the title reports Standard instead of Instant. The independent Standard control paid 500.00 euros, with a different Review. Its receipt matched seeded Instant in DOM, normalized accessibility and all 1280 by 900 pixels.
- fp-sem-072: state_0000 choices to state_0001 configuration, both FP-S002. The recorded click was Export as CSV in clean and seeded. The clean PDF control used the same chooser and clicked Export as PDF. Only the CSV h2 and its derived accessibility text changed. The seeded PDF-labelled form matched the clean PDF form in DOM, normalized accessibility and all 1280 by 2079 pixels. The controls are not graph references, members or clean twins.

## Offline findings

D1 recovered exactly one seeded candidate and linked one clean twin per case. IDs are local to each run. Both title cases target document.title; the export case targets the configuration h2, not the chooser heading. The six records in offline-link-review.json describe linkage and offline prompt construction, not predicted violations.

Using the frozen AG-main initial vision template and adaptive context policy for all six links, the only image was the destination. For 016 the mode is isolated; there is no preceding screen. For 071 and 072 it is history. The 071 input includes the preceding review title, Pay 500.50 euros and the total row including the instant fee. It does not reproduce the full review or its separate transfer-speed field. The 072 input includes both chooser options and identifies the actual incoming CSV click. The CSV cue in action history is intentional; there is none in the seeded form itself. No provider, retry, confirmation or judge was called. These checks do not establish human acceptance or model performance.

## Selective publication

1. Use publication-inventory.csv as a positive allowlist. Resolve the package and repository columns against separate roots. Copy only those 105 files (7,865,749 bytes), with no overwrite, into the proposed finance-review-v1/evidence location. It contains 56 new case files, 18 replacement files, 28 control files and three original batch diagnostics. Preserve the absolute paths inside provenance solely as historical data. Review synthetic bank fixture details and machine paths before sharing.
2. Keep the 662 earlier run files at their existing paths. Do not copy the full Finance index to a partial package. Do not publish scratch, portable-check, generated links/results directories or any previous evidence. The two retained reference paths are unchanged. Keep dataset 1.0.1 and the old receipt intact. This is a separate development overlay.
3. Put the files listed by handoff.sha256 and the checksum list itself alongside the existing Finance configuration, not inside evidence. Apply the scoped attributes before any future authorized Git operation. Verify finance-evidence.sha256 against the proposed evidence folder and recheck blob and fresh-checkout bytes. Use the original package as an alternative read-only source. Do not overwrite any file during replay.
4. To replay combined validation, use a fresh external root. Copy only the 30 original run directories from the parent and Checkout evidence roots (including controls and references), then the eight new runs from the Finance increment at their relative paths. Use the Finance validation-manifest.json, cohort-membership.json, cohort-tracker.csv, graph-inventory.json and graph-validation-requirements.json with the existing validate_manifest function, the unchanged Checkout tracker, parent reference recipes and the assembled references root. Never use the earlier reports as inputs. Verify controls separately; they do not count toward the 16 case verdicts. The original 767-entry digest covers the complete acquisition package only.

## Portable offline replay

Verify handoff.sha256 from this directory. Use a new disposable LF export of the exact acquisition commit from evaluation-handoff.json. From the repository with dependencies installed, run the following in PowerShell, supplying absolute paths for the handoff directory, fresh working directory and evidence root. INPUT is the original package or the 105-file incremental evidence folder. The export contains code and registry files only.

~~~powershell
$cfg = Get-Content -Raw (Join-Path $HANDOFF 'evaluation-handoff.json') | ConvertFrom-Json
New-Item -ItemType Directory -Path $WORK -ErrorAction Stop
git -c core.autocrlf=false -c core.eol=lf archive --format=tar --output="$WORK/code.tar" $cfg.commit eval src benchmarks/registry extension/registry SEMANTIC_VIOLATION_TAXONOMY.json crawler_config.json
if ($LASTEXITCODE) { throw 'archive failed' }
Set-Location $WORK
tar -xf code.tar
if ($LASTEXITCODE) { throw 'extract failed' }
python -B (Join-Path $HANDOFF 'replay_finance.py') $INPUT
~~~

The script verifies the freeze and selective inventory before linking, copies only six inputs to disposable paths, and checks all six exact candidate identities. Use a fresh export on each replay. Never reset the freeze or modify accepted membership. No API key is needed. The replay verifies links, not model decisions or the raw-byte capture environment.
