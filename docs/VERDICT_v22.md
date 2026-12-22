# Formal verdict — release_weak_v2.2 (train 691,065 / val 36,791), 2026-12-23

## 1. Combined pass (combined_pass.py @093efde, --unit slice, --max-len 512): PASS
- Containment: 0 foreign contents; 6,350 train / 302 val new contents are all v2_origin=regen
  (ctu_aec 445+42, s7_safe_smartscan 5,441, s7_safe_pick_v1 464, eval_gold 260) - pending the two substitute guards below.
- 0 non-anchor_slice rows; 0 duplicate file rows; truncation at 512: train 25/196,963 positives, val 1/8,116.
- Val now carries w=1.0 gold cells in all 10 classes (eval pool 140 pos / 538 neg before drops; per class in ASSEMBLY_REPORT).
- Metadata shortcuts (weighted single-field AUC, train): max src 0.994 (CTU; driven by gold concentration in ctu_aec,
  within-source pos AND neg present), max anchor 0.85; positives in no-negative (src,anchor) groups: <=8% every class
  (TOD 0.7%, UR 1.8% - down from 62.8% / 80% in v2.1 thanks to the s7 hard negatives).
- RESULT file: RESULT_combined_pass_v22_final.json.

## 2. Independent final audit (independent second audit): PASS
- 0 dup row_id, 0 train/val content overlap, 0 CTU family in both splits; eval cells match ASSEMBLY_REPORT exactly;
  user assert holds: no (class x src_kind x vuln_type) cell with eff-positives but no eff-negative.
- Thin-negative cells (only 2): UncheckedCall corpus|MishandledException neg 12.4% (715/104);
  UnusedReturn corpus|CallToUnknown neg 2.2% (388/13).
- OPEN (user decision, not material): 9 negative-only rows share a seq-hash with a live positive - an ordering artifact
  (positive at dedupA, cell turned off later; the no-delete-after-off rule forbids removing them). Options: allow
  re-dedup of <=9 rows, or accept and log.

## 3. fix(b) by solc_version delta (independent second audit): 0 mismatches;
  +18,236 newly cleared (solc says >=0.8, era string missed), 36 wrongly-cleared restored, of 193,921 v1 IntegerOU positives.

## 4. Pending before the train gate opens
- leak_check @2a7ed8b on the final files (running, assembly session).
- cgt22: holdout clone matcher on the final build; my confirm = 0 hits on any eligible CGT/witness family (a hit = assembly FAIL).
- USER: stop-condition answer (eval-eligible classes 2 < 3; proposed lift = attach ~5.2k trainset_v2 TRAIN-split items as
  eval cells through the same pipeline+gates) and the 9-row note above.
