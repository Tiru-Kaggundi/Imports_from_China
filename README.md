# India's imports from China (+ Hong Kong): FY2025-26 refresh

Data and code behind a full refresh of the Indian Westerlies post
[*China's share in India's Imports: An analysis with focus on Intermediates and Capital Goods*](https://indianwesterlies.substack.com/p/chinas-share-in-indias-importshtml)
(May 2024, FY2023-24 data). The new post will be rebuilt around FY2025-26 data and
April–September 2026, and will link back to the 2024 post.

## Key conventions

| Item | Choice |
|---|---|
| Partner | **China + Hong Kong reported together everywhere** ("China+HK"). The 2024 post used China alone. |
| Headline period | FY2025-26 (April 2025–March 2026), series from FY2022-23 |
| Latest momentum | April–September 2026 vs April–September 2025 |
| Source | DGCI&S, India's imports by HS8 × country (USD, INR, quantity) |
| Classification | HS6 → UN BEC Rev. 5 end use: INT / CAP / CONS, plus the hybrid classes (CONS/INT, CAP/CONS, etc.) as in the 2024 post |
| China+HK share | China+HK imports of the product ÷ India's imports of the product from all countries |
| Units | USD million unless stated |

## Repository layout

```
data/
  raw/dgcis/            # DGCI&S HS8 x country extracts (to be added)
  reference/            # concordances: HS2012/HS2017 -> BEC5 (HS2022 -> BEC5 to be added)
  legacy_2024/          # inputs and outputs of the 2024 post (China-only, FY21-FY24)
docs/
  PLAN.md               # analysis plan for the refresh
  data_request.md       # what data is needed and in what format
  original_post_figures/  # all charts and tables from the 2024 post, for reference
  policy_measures_template.csv  # template for the trade-measures tracker
scripts/
  legacy/               # 2024 plotting script (hard-coded values)
figures/                # outputs of the refresh
```

## What came over from `Trade_Stuff`

Only what this analysis needs was copied:

- `data/legacy_2024/china_import_analysis_fy2021_2024.xlsx`: the 2024 working
  workbook. It holds TradeStat China-only HS6 imports for FY2020-21 to FY2023-24,
  the UNCTAD stage-of-processing concordance and the HS→BEC5 sheets.
- `data/reference/hs2012_to_bec5.csv` and `hs2017_to_bec5.csv`: the BEC5 sheets
  extracted to CSV.
- `data/legacy_2024/china_imports_hs6_bec5_fy2021_2024.csv`: the workbook's
  `final_sheet` (HS6 imports with BEC5 tags), kept as the 2024 baseline.
- `data/legacy_2024/bec_summary_fy2021_2024_china_only.csv`: the BEC summary table
  from the 2024 post, transcribed from the published image.
- `scripts/legacy/china_import_stack_plot.py`: the 2024 stacked-bar script.

## Status

Planning. See [`docs/PLAN.md`](docs/PLAN.md).
