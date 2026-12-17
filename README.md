# How Dependent Is India on China Now? (FY2025-26 & H1 FY27 Refresh)

Data and code behind the *Indian Westerlies* post
[*How Dependent Is India on China Now?*](https://indianwesterlies.substack.com/p/how-dependent-is-india-on-china-now)
(December 2026), a full **FY2025-26** and **April–September 2026** (H1 FY27) refresh of the May 2024 analysis
[*China's share in India's Imports: An analysis with focus on Intermediates and Capital Goods*](https://indianwesterlies.substack.com/p/chinas-share-in-indias-importshtml).

## Key conventions

| Item | Choice |
|---|---|
| Partner | **China + Hong Kong reported together everywhere** ("China+HK"), stored separately in the master dataset so China-only, Hong Kong-only, and China+HK ex-Chapter 71 (precious metals/diamonds) are always transparent. |
| Headline period | FY2025-26 (April 2025–March 2026), annual series from FY2022-23 |
| Latest momentum | April–September 2026 (H1 FY27) vs April–September 2025 (H1 FY26), with monthly detail |
| Source | DGCI&S, India's merchandise imports (including re-imports) by **Country of Consignment** × HS6 (Stage 1) and targeted HS8 with quantity/unit (Stage 2) |
| Classification | HS2022 → UN BEC Rev. 5 end use (`INT` / `CAP` / `CONS` + 6 dual-use hybrid classes, plus folded 3-way split where first-listed use wins; `851713` smartphones = `CONS` as in 2024) |
| China+HK share | China+HK imports of the product ÷ India's imports of the product from all 236 countries |
| Units | Exact USD in master parquet; USD million in processed summary CSVs unless stated |

## Headline data snapshot (verified DGCI&S HS6)

| Partner | FY2022-23 | FY2023-24 | FY2024-25 | FY2025-26 | H1 FY26 (Apr–Sep 25) | H1 FY27 (Apr–Sep 26) | H1 YoY |
|---|---:|---:|---:|---:|---:|---:|---:|
| **World (All 236 countries)** | $715.97B | $673.99B | $721.20B | $775.71B | $376.17B | $437.82B | +16.4% |
| **China (`CHINA P RP`)** | $98.51B | $101.73B | $113.45B | $131.62B | $62.86B | $80.36B | +27.8% |
| **Hong Kong (`HONG KONG`)** | $18.27B | $20.37B | $19.73B | $24.32B | $11.72B | $12.45B | +6.2% |
| **China + Hong Kong** | $116.78B | $122.10B | $133.17B | $155.94B | $74.58B | $92.81B | +24.4% |
| **China+HK Share of World** | 16.31% | 18.12% | 18.47% | 20.10% | 19.83% | 21.20% | — |
| **China+HK Exports** | $25.20B | $24.90B | $20.32B | $27.55B | $12.13B | $16.49B | +35.9% |
| **China+HK Trade Deficit** | -$91.58B | -$97.20B | -$112.86B | -$128.39B | -$62.46B | -$76.32B | +22.2% |
| **China+HK Share of India's Deficit** | 34.57% | 41.03% | 39.81% | 38.41% | 39.81% | 42.81% | — |

- **Reconciliation vs. 2024 post:** FY2023-24 China-only total ($101.73B) agrees with the 2024 TradeStat figure ($101.70B) within **+0.025%**.
- **BEC Rev. 5 coverage:** **99.9999%** of China+HK FY2025-26 imports mapped ($0.14M unclassified).
- **Folded 3-way split (China+HK):** FY2025-26 = **74.3% INT / 20.1% CAP / 5.5% CONS**; H1 FY27 = **76.6% INT / 18.7% CAP / 4.8% CONS**.

See [`data/processed/data_audit_report.md`](data/processed/data_audit_report.md) for the complete cleaning and reconciliation log.

### Data & methodological updates (17 December 2026)
- **Ireland consignment shift (`851779`, `854231`, `854232`):** Because DGCI&S reports imports by Country of Consignment, $3.35B of phone parts, processors, and memory chips consigned from Ireland in H1 FY26 dropped to $3.1M in H1 FY27 as billing shifted onto Asian/Chinese lines. Counting those three Irish lines alongside China+HK adjusts aggregate H1 FY27 YoY import growth from **+24.4% to +19.1%** and keeps combined `851779` phone-part share flat around **89.2%–89.7%** (excluding `851779`, the ≥80% concentration share edged down from 21.6% to 20.3%).
- **Monthly medians for HS8 unit values (`scripts/08_stage2_hs8_analysis.py`, `scripts/09_stage2_figures.py`):** Raw DGCI&S monthly `.xls` files contain single-month quantity glitches in H1 FY27 for silicon wafers (`38180010`, June 2026), Hong Kong metal magnets (`85051190`, May 2026), embroidery machines (`84479020`, June 2026), and EV cars (`87038030`, August 2026). Figures `10` and `12` (Post Figures 9 and 6) now use **monthly medians** to filter out single-month anomalies; Figure `11` (Post Figure 7) updates Penicillin MIP USD benchmarks to H1 FY27 exchange rates (~₹94/$).
- **Policy tracker (`docs/policy_measures_tracker.csv`):** Updated `POL-04` (DGTR solar cell ADD Case `AD(OI)-24/2024`, Sep 2025) from `Recommended (pending MoF)` to `Lapsed (not notified)` past the statutory 3-month Rule 18(1) window.

## Repository layout

```
data/
  raw/dgcis/            # Raw DGCI&S .xls exports (gitignored; kept locally to reproduce)
  reference/
    unsd/               # Official UNSD HS2022->BEC5, HS2022->HS2017 tables & H6.json descriptions
    hs2012_to_bec5.csv  # Legacy HS2012 -> BEC5 concordance
    hs2017_to_bec5.csv  # Legacy HS2017 -> BEC5 concordance (carries dual-use BEC5Code2 hybrids)
    hs2022_to_bec5.csv  # Built HS2022 -> BEC5 concordance (5,762 HS6 codes + audit columns)
    china_major_partners_cy2025.csv # Official China GACC CY2025 partner trade & surpluses (vs CY2022)
  processed/
    dgcis_imports_hs6_master.parquet        # Unified (country x HS6) master table, exact USD
    dgcis_imports_hs6_china_hk_summary.csv  # HS6-level China, HK, China+HK, ASEAN-5, East Asia-3 & World (USD M)
    dgcis_imports_country_totals.csv        # All 236 import partner countries across FY23-FY26, H1 & 12 months
    dgcis_imports_bec5_summary.csv          # Detailed (9-class) & folded (3-class) BEC5 tables
    dgcis_exports_country_totals.csv        # All 244 export partner countries across FY23-FY26, H1 & 12 months
    dgcis_trade_balance_summary.csv         # Headline Imports, Exports, Deficit & Shares (China+HK, China, HK, ASEAN-5, World)
    data_audit_report.md                    # Automated Stage 1 HS6 cleaning, deduplication & reconciliation audit
    dgcis_imports_hs8_selected_master.parquet # Stage 2 HS8 master (12 Asian/US partners x 10,757 HS8, exact USD + Qty + Unit)
    hs8_stage2_slice.csv                    # Sliced 7 spotlight/policy buckets (121 HS8 codes x 11 complete partners, uniform units)
    hs8_audit_report.md                     # Automated Stage 2 HS8 audit & $0.00 reconciliation vs Stage 1 HS6
    analysis/
      dependence_summary.csv                # Concentration tiers (>=50%, >=80%, >=90%) FY23-H1 FY27
      high_dependence_gt80_fy26.csv         # All 722 HS6 lines with >=80% China+HK share in FY25-26
      top_items_by_bec_class.csv            # Top items in INT / CAP / CONS (FY24 vs FY26 rank)
      surges_fy26_and_h1_fy27.csv           # Biggest dollar surges in FY26 and H1 FY27
      sector_spotlights_hs6.csv             # Sector scorecard across FY24, FY26, H1 FY26, H1 FY27
      asean_rerouting_check.csv             # China+HK share drops vs ASEAN-5 share gains (FY24 -> FY26 / H1 FY27)
      policy_before_after_hs6.csv           # Empirical HS6 join against the 15 trade-policy measures
      tables_for_post.md                    # Publication-formatted Stage 1 Markdown tables (incl. full 9-class BEC5)
      hs8_penicillin_mip_monthly.csv        # Stage 2: Penicillin-G, Amox & 6-APA monthly $/kg vs DGFT MIP floors
      hs8_steel_safeguard_prices.csv        # Stage 2: Flat steel HS8 $/MT vs CBIC safeguard CIF floors
      hs8_petrochem_post_qco_benchmarks.csv # Stage 2: Post-QCO Styrene, PTA & PP China $/MT vs Korea/ASEAN
      hs8_solar_rerouting_prices.csv        # Stage 2: Solar cells/glass/frames/EVA China vs ASEAN-5/Laos prices
      hs8_electronics_and_liion_decomposition.csv # Stage 2: Volume vs unit-price decomposition across 20 key HS8 lines
      hs8_dumping_scanner_all.csv           # Stage 2: Economy-wide HS8 dumping screen (volume up, price down)
      stage2_tables_for_post.md             # Publication-formatted Stage 2 HS8 tables
  legacy_2024/          # Inputs and outputs of the 2024 post (China-only, FY21-FY24)
docs/
  PLAN.md                       # Analysis plan for the refresh
  data_request.md               # Data specification
  original_post_figures/        # All 16 charts and tables from the 2024 post, for reference
  policy_measures_tracker.csv   # 15 verified India/China/Global trade measures (May 2024-Dec 2026) with primary-source URLs
  policy_measures_template.csv  # Template for the trade-measures tracker
  post_draft_fy26.md            # Complete Substack post draft (Stage 1 HS6 + Stage 2 HS8, Indian Westerlies voice)
scripts/
  01_build_concordance.py           # Builds data/reference/hs2022_to_bec5.csv from official UNSD tables
  02_clean_dgcis.py                 # Weaves, deduplicates, validates & merges raw DGCI&S HS6 imports
  03_clean_exports_trade_balance.py # Cleans DGCI&S country exports & builds unified trade-balance summary
  04_stage1_analysis.py             # Generates all Stage 1 HS6 analytical tables in data/processed/analysis/
  05_build_tables_and_policy_join.py# Joins policy tracker to HS6 data & formats Substack Markdown tables
  06_figures.py                     # Generates 9 high-resolution Stage 1 charts (01-09; 300-600 dpi)
  07_clean_hs8_stage2.py            # Cleans, validates, reconciles & slices Stage 2 HS8 Value+Qty+Unit files
  08_stage2_hs8_analysis.py         # Runs HS8 unit-value, trade-remedy & economy-wide dumping analysis
  09_stage2_figures.py              # Generates 3 high-resolution Stage 2 HS8 charts (10-12; 350 dpi)
  legacy/                           # 2024 plotting script (hard-coded values)
figures/                            # 12 high-resolution charts (01_*.png through 12_*.png; 300-600 dpi)
```

## Figure map (Substack post → repo file)

Because the three Stage 2 HS8 charts (`10`–`12`) appear earlier in the narrative flow than their script numbering, this index maps each figure in the post to its file in `figures/`:

| Post Figure | File in `figures/` | Resolution | Topic |
|---|---|---:|---|
| Figure 1 | `01_headline_trade_balance_fy23_h1fy27.png` | 300 dpi | Bilateral trade balance & share of India's imports/deficit |
| Figure 2 | `02_bec_stacked_bar_fy23_h1fy27.png` | 300 dpi | UN BEC Rev. 5 folded end-use split (FY23–H1 FY27) |
| Figure 3 | `03_dependence_bubble_fy26.png` | 600 dpi | HS6 concentration bubble map (644 lines ≥$30M) |
| Figure 4 | `04_dependence_shift_fy24_to_h1fy27.png` | 350 dpi | China+HK share shifts across key HS6 lines (FY24 → H1 FY27) |
| Figure 5 | `05_sector_spotlights_fy24_fy26_h1fy27.png` | 350 dpi | Top 10 sector scorecard (value, momentum & share) |
| Figure 6 | `12_hs8_solar_arbitrage_prices.png` | 350 dpi | HS8 solar forensics: glass, $577/MT frame arbitrage & wafers |
| Figure 7 | `11_hs8_trade_remedy_price_tests.png` | 350 dpi | HS8 policy tests: Penicillin MIP, steel CIF floors & petrochemicals |
| Figure 8 | `06_top_surges_h1_fy27.png` | 300 dpi | Top 12 surging HS6 imports in H1 FY27 |
| Figure 9 | `10_hs8_volume_vs_price_decomposition.png` | 350 dpi | HS8 physical volume vs. landed unit-price decomposition |
| Figure 10 | `07_asean_rerouting_fy24_to_fy26.png` | 300 dpi | ASEAN-5 rerouting check (China+HK loss vs. ASEAN-5 gain) |
| Figure 11 | `08_policy_scorecard_hs6.png` | 350 dpi | Empirical HS6 impact of India's 2024–26 trade measures |
| Figure 12 | `09_china_global_partners_cy2025.png` | 300 dpi | China's global trade surpluses by partner (GACC CY2025 vs. CY2022) |

## Reproducing the data pipeline

```bash
python scripts/01_build_concordance.py
python scripts/02_clean_dgcis.py
python scripts/03_clean_exports_trade_balance.py
python scripts/04_stage1_analysis.py
python scripts/05_build_tables_and_policy_join.py
python scripts/06_figures.py
python scripts/07_clean_hs8_stage2.py
python scripts/08_stage2_hs8_analysis.py
python scripts/09_stage2_figures.py
```

## What came over from `Trade_Stuff`

Only what this analysis needs was copied:

- `data/legacy_2024/china_import_analysis_fy2021_2024.xlsx`: the 2024 working workbook.
- `data/reference/hs2012_to_bec5.csv` and `hs2017_to_bec5.csv`: the BEC5 sheets extracted to CSV.
- `data/legacy_2024/china_imports_hs6_bec5_fy2021_2024.csv`: the workbook's `final_sheet` (HS6 imports with BEC5 tags), kept as the 2024 baseline.
- `data/legacy_2024/bec_summary_fy2021_2024_china_only.csv`: the BEC summary table from the 2024 post, transcribed from the published image.
- `scripts/legacy/china_import_stack_plot.py`: the 2024 stacked-bar script.

## Status

- [x] **Concordance (`HS2022 → BEC5`):** Built and audited ([`data/reference/hs2022_to_bec5.csv`](data/reference/hs2022_to_bec5.csv)).
- [x] **Stage 1 HS6 imports ingestion:** All 33 DGCI&S `.xls` files (FY23–FY26 + monthly Apr–Sep 2025 & Apr–Sep 2026) cleaned, merged, and verified ([`data/processed/data_audit_report.md`](data/processed/data_audit_report.md)).
- [x] **Exports & trade balance:** Country-level exports (FY23–FY26 + monthly Apr–Sep 2025 & Apr–Sep 2026) cleaned and joined to imports ([`data/processed/dgcis_trade_balance_summary.csv`](data/processed/dgcis_trade_balance_summary.csv)).
- [x] **Stage 1 HS6 analysis, policy tracker & charts:** Analytical tables ([`data/processed/analysis/tables_for_post.md`](data/processed/analysis/tables_for_post.md)), 15-measure primary-source policy tracker ([`docs/policy_measures_tracker.csv`](docs/policy_measures_tracker.csv)), China GACC CY2025 partner dataset ([`data/reference/china_major_partners_cy2025.csv`](data/reference/china_major_partners_cy2025.csv)), and 9 high-resolution charts (`01`–`09`; 300–600 dpi).
- [x] **Stage 2 HS8 unit-value & trade-remedy verification:** All 15 DGCI&S HS8 `.xls` files (10,757 HS8 codes × 11 complete Asian partners, reconciling to `$0.00` against HS6) cleaned, sliced, audited ([`data/processed/hs8_audit_report.md`](data/processed/hs8_audit_report.md)), and visualised in 3 additional 350-dpi charts (`10`–`12`).
- [x] **Published Substack post:** [*How Dependent Is India on China Now?*](https://indianwesterlies.substack.com/p/how-dependent-is-india-on-china-now) published on *Indian Westerlies* (December 2026) with all 12 high-resolution (300–600 dpi) charts and 9 verified tables; local markdown draft archived in [`docs/post_draft_fy26.md`](docs/post_draft_fy26.md).

See [`docs/PLAN.md`](docs/PLAN.md) for the full plan.
