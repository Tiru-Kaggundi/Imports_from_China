# Data request (DGCI&S)

Drop files in `data/raw/dgcis/`. Excel or CSV both work, with one file per period or
one combined file. Keep the raw downloads unedited; cleaning happens in code.

## 1. Imports: HS8 × country (essential)

| Period | Needed |
|---|---|
| FY2022-23, FY2023-24, FY2024-25, FY2025-26 (April–March) | yes |
| April–September 2025 and April–September 2026 | yes |
| Monthly, April 2024 to September 2026 | nice to have (better surge detection) |

Columns: `period, hs8, description, country, value_usd, value_inr, quantity, unit`.

- **All countries** if possible, since China+HK shares need the world total per product.
- If not, at least: China, Hong Kong, Vietnam, Malaysia, Singapore, Thailand,
  Indonesia, Korea, Japan, Taiwan, plus **India's total imports from all countries** per HS8.
- **Quantity and unit** are needed for unit-value (price) analysis.

## 2. Exports to China and Hong Kong (essential, can be totals)

India's exports to China and to Hong Kong for the same periods. HS8 or HS6 is ideal;
annual totals are enough for the trade-balance chart.

## 3. Optional

- China's trade with its main partners for CY2024 and CY2025 (China Customs or UN
  Comtrade), to replace the Wikipedia CY2022 table. Claude can try fetching this.
