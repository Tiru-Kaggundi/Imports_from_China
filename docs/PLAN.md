# Plan: refreshing "China's share in India's imports" for FY2025-26

## 0. What the 2024 post did (baseline)

- Source: Commerce Ministry TradeStat, HS6, **China only**, FY2020-21 to FY2023-24.
- HS6 mapped to UN BEC Rev. 5 end use (INT / CAP / CONS and six hybrids) through
  the HS2017→BEC5 sheet. Some HS2022 codes were mapped by hand.
- Headline: $101.7 bn imported from China in FY24, of which 67% intermediates and
  17% capital goods (71% / 22% / 7% after the hybrids were folded in).
- Tables: top items in each class; items where China supplies more than 80% (by
  class); surge list (FY24 vs FY23); China's CY2022 partner table (Wikipedia).
- Story: India imports a lot from China, as everyone does. Most of it is inputs
  and machinery. Surges mostly reflect supply chains moving into India; solar is
  the exception (rerouted via ASEAN). Respond with WTO-compliant trade remedies, and
  watch for diversion after the US and EU measures.

All 16 charts and tables are saved in `docs/original_post_figures/`.

## 1. Data decisions

| Decision | Choice | Why |
|---|---|---|
| Partner | China + Hong Kong, everywhere (stored separately in master table) | Author's choice. DGCI&S reports imports by **Country of Consignment**, so Hong Kong is substantial ($24.3B in FY25-26), split ~50% electronics/machinery (Ch 84–85: $12.1B) and ~41% precious metals & diamonds (Ch 71: $10.0B). Keep China and HK separate in the clean table so we report China+HK as headline while explicitly distinguishing HK bullion/diamonds from Greater China electronics. |
| Headline year | FY2025-26 (April–March) | Complete year that can be compared with the FY24 post |
| Series | FY2022-23 to FY2025-26 | Four years, as in the 2024 post. FY21 and FY22 come from the legacy file, China-only, and are flagged. |
| Momentum | April–September 2026 vs April–September 2025 (monthly breakdown available) | Uses the latest data without mixing fiscal years |
| Granularity | **Two-stage:** Stage 1 = full HS6 × all countries (for composition, shares, dependence, ASEAN rerouting, and value surges); Stage 2 = targeted HS8 (with quantity & unit) for shortlisted spotlight sectors and trade-remedy lines | Lets HS6 identify the exact sectors/codes that matter before pulling HS8 unit values and policy-line series |
| Shares | China+HK ÷ world, per product | Computed across all 236 countries from DGCI&S |
| Prices | Unit value = value_usd / quantity, by HS8 (Stage 2) | Dumping and over-supply signal for spotlight sectors |

Reconciliation (verified): FY2023-24 China-only total in DGCI&S ($101.73B) matches the 2024 post's TradeStat total ($101.70B) within **+0.025%** (well inside the 1% tolerance).

## 2. Concordance work

1. Build the **HS2022 → BEC5** mapping. Get the UN correlation table (UNSD/WITS)
   first. If HS2022 → BEC5 is not published, chain HS2022 → HS2017 → BEC5, and
   reuse the hand-made 2024 mappings for new codes (such as 854142/854143 and
   851713/851714).
2. Keep the **hybrid** classes as in 2024, and also report a "folded" 3-way split
   (first-listed use wins), as in the 2024 stacked chart.
3. Output a coverage report: share of import value left unmapped (target: under 0.5%).

## 3. Structure of the new post (proposed)

The refresh should lead with what has **changed since 2024**, not repeat the 2024
walkthrough.

1. **The headline numbers.** China+HK imports, exports, deficit, and China+HK's
   share of India's total imports, FY23 to FY26 plus H1 FY27. One-line comparison
   with the 2024 post's $101.7 bn.
2. **What we buy: composition.** BEC stacked bar (updated from 2024) and summary
   table with hybrids. Has the intermediate share kept rising?
3. **How dependent are we?** (new) A bubble chart for every HS6 product: import
   value from China+HK against China+HK share. Count and value of products where
   China+HK supplies more than 80% and more than 50%, FY24 vs FY26. Did dependence
   deepen or spread?
4. **Top items by class.** Merged and slimmer than in 2024: one table per class,
   showing the FY24 rank next to the FY26 rank. Hybrids go to an appendix.
5. **Sector spotlights.** 4–5 of these, each with value, China+HK share, unit
   value and the relevant policy:
   - electronics: phone parts (851779), ICs (8542xx), displays, PCBs, laptops
   - solar: cells and modules (854142/43); approved-manufacturer list (ALMM); routing via ASEAN
   - pharma APIs: penicillin, rifampicin etc. (2941xx); bulk-drug PLI
   - steel and aluminium: safeguard and anti-dumping duties
   - fertilisers and specialty chemicals: DAP and urea, plus China's export curbs
   - machinery: tunnel boring machines, cranes, textile machinery; lithium-ion cells (850760)
6. **Surges and price signals.** FY26 vs FY25 and H1 FY27 vs H1 FY26. Flag items
   whose value or volume is sharply up while unit value is down. Cross-check with
   the policy tracker.
7. **Rerouting check.** For products under India's measures, compare the shares
   of China+HK and of the ASEAN countries (Vietnam, Malaysia, Thailand, Indonesia,
   Singapore) before and after each measure.
8. **What the government has done, and has it worked?** Measures since May 2024 in
   a timeline chart, plus a table comparing imports before and after each measure.
9. **The global backdrop.** US tariffs on China and on India, EU measures,
   diversion of Chinese over-supply, and China's export curbs aimed at India. The
   China-partners table updated to CY2025.
10. **So what.** Updated recommendations, checked against the 2024 ones.

## 4. Policy and news scan

Window: May 2024 to November 2026, with older measures included where still in force.

| Measure | Primary source |
|---|---|
| Anti-dumping / countervailing duty: initiations, final findings, duty imposed | DGTR findings; CBIC Customs (ADD) notifications |
| Safeguard duties (e.g. steel flat products) | DGTR; CBIC |
| Minimum import price, restrictions, licensing (e.g. IT hardware import management) | DGFT notifications |
| BIS quality control orders: issued and withdrawn | BIS, DPIIT, gazette |
| Solar: approved-manufacturer list for modules and cells (ALMM List I/II), basic customs duty | MNRE |
| Tariff changes (Union Budgets 2025 and 2026) | CBIC; Budget documents |
| FDI from countries bordering India (Press Note 3), app bans | DPIIT; MeitY; PIB |
| China's measures affecting India (rare earths, specialty fertilisers, machinery) | MOFCOM; PIB/MEA; credible news |

Each measure gets logged in `docs/policy_measures_template.csv` with HS codes, so
it can be joined to the trade data. Every row must have a primary-source link; news
reports alone are not enough.

## 5. Build steps (once the data arrives)

1. `scripts/01_clean_dgcis.py`: read the raw DGCI&S files into one long parquet
   file; standardise country names; build China+HK; validate totals against the
   published DGCI&S/TradeStat aggregates.
2. `scripts/02_concordance.py`: HS2022 → BEC5 mapping plus the coverage report.
3. `scripts/03_aggregates.py`: headline numbers, BEC splits, shares, dependence counts.
4. `scripts/04_surges_unit_values.py`: surge list and price signals.
5. `scripts/05_rerouting.py`: ASEAN comparison.
6. `scripts/06_policy_join.py`: join the policy tracker to the trade data and
   compare imports before and after each measure.
7. `scripts/07_figures.py`: charts at 300 dpi in a consistent style, exported tables.
8. Post draft in the Indian Westerlies voice, written in Markdown first.

## 6. Open questions

- Fold the hybrid classes into the 3-way split for the headline chart (as in 2024),
  or show them separately?
- Which threshold to use for "dependence": China+HK share above 80% (as in 2024),
  with 50% as a secondary cut?
- Which spotlight sectors to keep (pick 4–5 from section 3.5).
