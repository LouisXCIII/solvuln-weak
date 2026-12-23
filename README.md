# SolVulnWeak v2.2-public — Solidity vulnerability detection dataset with honest label weights

712,400 program-slice rows (train 675,943 / val 36,457) + the cleaned .sol source of every file (sources.tar.gz, 55,204 files named <content_sha256>.sol) over 10 vulnerability classes, built from publicly
available Solidity sources (verified on-chain contracts, public audit-contest repositories, public benchmarks).
**Every positive label carries a weight equal to the blind-measured precision of the labelling source** — nothing
is presented as ground truth unless it measured as such.

## Why another dataset
Published smart-contract datasets measure poorly: 20–71% wrong labels (Croft et al., ICSE'23), massive
train/test clone leakage, and metadata shortcuts that let models score 0.99 without reading code. We measured all
three failure modes on our own data and rebuilt it: this release is the result, with the audits included.

## What is different
- **Label weights = measured precision.** Each (class, source, era) weight comes from blind two-rater samples
  (docs/PRECISION_MAP_v2.json: value, n, basis). A Reentrancy rule label is worth 0.06 because that is what it
  measured. Nothing was silently dropped; quality lives in the weight (docs/REWEIGHT_REPORT.json).
- **Clone-closed against our evaluation sets.** Function-level closure (exact hash, identifier-abstracted hash,
  token-4-gram Jaccard >= 0.5 on >= 40-token functions, whitespace-equal files) against every held-out pool.
  The held-out pools themselves are withheld so they cannot burn into future training sets.
- **Shortcut-audited.** Single-metadata-field AUC and label-determined group shares are reported in
  docs/RESULT_combined_pass_v22_final.json; hard negatives were added where a source had positives only.
- **Independent verdict.** docs/VERDICT_v22.md is the pre-training audit (containment, hygiene, counts, caveats).

## Schema (one JSON per line, gzip)
`row_id, content_sha256, file_name, fn [name, line_start, line_end], anchor {pattern_id, line, vuln_type},
slice_lines, line_order, indices (vocab-v9 token ids), token_lines, edges (PDG line relations), n_tokens,
pragma_era, solc_version, ast_mode, src_kind, group_id, split, y[10], w[10], y_weak[10], w_weak[10], y_soft[10],
eval[10], tier[10], weak_tier[10], prov {class: [source:rule, ...]}, tokenization_source, v2_origin`.
Classes (index order): IntegerOU, DoS, Reentrancy, CallToUnknown, DoSGas, UncheckedCall, TOD, Timestamp,
UnusedReturn, AccessControl. A cell is trainable when `w[c] > 0` (target `y[c]`) else `w_weak[c] > 0`
(target `y_weak[c]`). `eval[c] == 1` marks evaluation-grade cells; the adjudicated gold-eval rows themselves are withheld from the public edition.

## Positive / negative cells per class
| class | train pos | train neg | val pos | val neg | max positive weight |
|---|---|---|---|---|---|
| IntegerOU | 154,432 | 485,525 | 2,435 | 1,369 | 0.23 |
| DoS | 19,509 | 649,119 | 394 | 1,044 | 0.14 |
| Reentrancy | 2,654 | 665,974 | 981 | 420 | 0.06 |
| CallToUnknown | 2,776 | 669,752 | 507 | 607 | 0.95 |
| DoSGas | 32,463 | 636,165 | 683 | 1,957 | 0.14 |
| UncheckedCall | 3,226 | 665,402 | 112 | 594 | 0.99 |
| TOD | 1,434 | 1,342 | 147 | 248 | 0.50 |
| Timestamp | 7,119 | 661,814 | 419 | 1,667 | 0.32 |
| UnusedReturn | 9,553 | 23,017 | 2,757 | 2,180 | 0.91 |
| AccessControl | 5,040 | 663,588 | 189 | 758 | 0.43 |

## Honest limitations (read before benchmarking)
1. Weak labels are weak: a 0.06-weight positive is wrong ~94% of the time; that is the measured state of public
   labelling for those classes, disclosed instead of hidden.
2. Val weak labels measure agreement with labelling sources, not truth; use the `eval` cells (weight-1.0,
   adjudicated) for model selection.
3. v2.2.2 is cut from the lineage-clean rebuild (base purity + one assembly pass, independently audited): licensed-source
   rows are gone upstream, and the 2,010 adjudicated gold-eval val rows are withheld together with the holdout pools.
   sources.tar.gz ships the cleaned source of every included file; decode_example.py maps any row back to tokens and lines.
4. Labels marked T4-AGENT / agent tiers were adjudicated by two independent LLM raters with measured agreement,
   not by humans; precision values quantify exactly how far to trust them.
5. Evaluation/holdout pools are withheld by design. Do not claim held-out results on files you selected yourself.

## License
Annotations, weights, manifests and documentation: CC BY 4.0. Underlying Solidity sources remain under their
original licenses/terms (verified on-chain code and public repositories); `content_sha256` identifies each file.

## Integrity
SHA256SUMS lists every asset. Row counts and per-class cells: PUBLIC_COUNTS.json.
