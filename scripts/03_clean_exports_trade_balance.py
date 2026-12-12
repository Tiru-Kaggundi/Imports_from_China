"""Clean and validate DGCI&S country-level exports and build the trade-balance summary.

Inputs (under `data/raw/dgcis/exports/`, gitignored):
- Yearly Export by Country (FY2022-23 to FY2025-26, exact USD)
- Monthly Export by Country (Apr-2025 to Sep-2025, exact USD)
- Monthly Export by Country (Apr-2026 to Sep-2026, exact USD)

Processed import input:
- `data/processed/dgcis_imports_country_totals.csv` (from `scripts/02_clean_dgcis.py`)

Outputs (under `data/processed/`):
- `dgcis_exports_country_totals.csv`: All export partner countries across FY23-FY26, H1 FY26/FY27, and 12 months (USD M)
- `dgcis_trade_balance_summary.csv`: Headline Imports, Exports, Balance/Deficit, Import/Export ratio & Deficit Share
"""

from __future__ import annotations

import glob
from pathlib import Path

import numpy as np
import pandas as pd
import xlrd

REPO_ROOT = Path(__file__).resolve().parents[1]
EXP_RAW_DIR = REPO_ROOT / "data" / "raw" / "dgcis" / "exports"
OUT_DIR = REPO_ROOT / "data" / "processed"
IMP_CTRY_FILE = OUT_DIR / "dgcis_imports_country_totals.csv"

COUNTRY_STD_MAP = {
    "CHINA P RP": "China",
    "HONG KONG": "Hong Kong",
    "U S A": "United States",
    "U ARAB EMTS": "United Arab Emirates",
    "U K": "United Kingdom",
    "KOREA RP": "South Korea",
    "KOREA DP RP": "North Korea",
    "VIETNAM SOC REP": "Vietnam",
    "SAUDI ARAB": "Saudi Arabia",
    "NETHERLAND": "Netherlands",
    "RUSSIA": "Russia",
    "SINGAPORE": "Singapore",
    "JAPAN": "Japan",
    "INDONESIA": "Indonesia",
    "GERMANY": "Germany",
    "THAILAND": "Thailand",
    "MALAYSIA": "Malaysia",
    "AUSTRALIA": "Australia",
    "QATAR": "Qatar",
    "TAIWAN": "Taiwan",
    "SWITZERLAND": "Switzerland",
    "IRAQ": "Iraq",
    "FRANCE": "France",
    "SOUTH AFRICA": "South Africa",
    "BRAZIL": "Brazil",
    "KUWAIT": "Kuwait",
    "PERU": "Peru",
    "PHILIPPINES": "Philippines",
    "MYANMAR": "Myanmar",
    "CAMBODIA": "Cambodia",
    "LAO PD RP": "Laos",
    "BRUNEI": "Brunei",
    "SRI LANKA DSR": "Sri Lanka",
    "BANGLADESH PR": "Bangladesh",
    "CONGO P REP": "Congo",
    "CONGO D. REP.": "DR Congo",
    "IRAN": "Iran",
    "OMAN": "Oman",
    "ITALY": "Italy",
    "BELGIUM": "Belgium",
    "SPAIN": "Spain",
    "CANADA": "Canada",
    "MEXICO": "Mexico",
    "TURKEY": "Turkey",
    "ISRAEL": "Israel",
    "POLAND": "Poland",
    "IRELAND": "Ireland",
    "SWEDEN": "Sweden",
    "AUSTRIA": "Austria",
    "FINLAND": "Finland",
    "DENMARK": "Denmark",
    "NORWAY": "Norway",
    "CZECH REPUBLIC": "Czechia",
    "UNSPECIFIED": "Unspecified",
}

ASEAN5 = {"VIETNAM SOC REP", "MALAYSIA", "THAILAND", "INDONESIA", "SINGAPORE"}
EAST_ASIA3 = {"KOREA RP", "JAPAN", "TAIWAN"}


def standardize_country(raw_name: str) -> str:
    return COUNTRY_STD_MAP.get(raw_name, raw_name.title())


def assign_partner_group(raw_name: str) -> str:
    if raw_name == "CHINA P RP":
        return "China"
    if raw_name == "HONG KONG":
        return "Hong Kong"
    if raw_name in ASEAN5:
        return "ASEAN-5"
    if raw_name in EAST_ASIA3:
        return "East Asia-3"
    return "Rest of World"


def load_export_xls(path: Path) -> tuple[str, pd.DataFrame]:
    wb = xlrd.open_workbook(str(path))
    sh = wb.sheet_by_index(0)
    r0 = [str(sh.cell_value(0, c)).strip() for c in range(sh.ncols)]
    r1 = [str(sh.cell_value(1, c)).strip() for c in range(sh.ncols)]
    if "COUNTRY OF DESTINATION" in r0:
        hr, title = 0, ""
    elif "COUNTRY OF DESTINATION" in r1:
        hr, title = 1, r0[0]
    else:
        raise ValueError(f"Header not found in {path}")
    headers = [str(sh.cell_value(hr, c)).strip() for c in range(sh.ncols)]
    rows = [[sh.cell_value(r, c) for c in range(sh.ncols)] for r in range(hr + 1, sh.nrows)]
    df = pd.DataFrame(rows, columns=headers)
    df["country_dgcis"] = df["COUNTRY OF DESTINATION"].astype(str).str.strip()
    assert df["country_dgcis"].is_unique, f"Duplicate country in {path.name}"
    for col in headers:
        if "Value($)" in col:
            df[col] = pd.to_numeric(df[col], errors="raise").astype("float64")
            assert (df[col] >= 0).all(), f"Negative value in {path.name} {col}"
    return title, df


def main() -> None:
    xls_files = sorted(Path(p) for p in glob.glob(str(EXP_RAW_DIR / "*.xls")))
    if len(xls_files) != 3:
        raise FileNotFoundError(f"Expected 3 export .xls files in {EXP_RAW_DIR}, found {len(xls_files)}")

    yr_df = m25_df = m26_df = None
    for p in xls_files:
        title, df = load_export_xls(p)
        cols = set(df.columns)
        if "2025-26 Value($)" in cols:
            yr_df = df
        elif "APR-25 Value($)" in cols:
            m25_df = df
        elif "APR-26 Value($)" in cols:
            m26_df = df
        else:
            raise ValueError(f"Unrecognized export file schema in {p.name}: {sorted(cols)}")

    assert yr_df is not None and m25_df is not None and m26_df is not None

    yr_map = {
        "2022-23 Value($)": "fy2022_23_usd",
        "2023-24 Value($)": "fy2023_24_usd",
        "2024-25 Value($)": "fy2024_25_usd",
        "2025-26 Value($)": "fy2025_26_usd",
    }
    m25_map = {
        "APR-25 Value($)": "m_2025_04_usd",
        "MAY-25 Value($)": "m_2025_05_usd",
        "JUN-25 Value($)": "m_2025_06_usd",
        "JUL-25 Value($)": "m_2025_07_usd",
        "AUG-25 Value($)": "m_2025_08_usd",
        "SEP-25 Value($)": "m_2025_09_usd",
    }
    m26_map = {
        "APR-26 Value($)": "m_2026_04_usd",
        "MAY-26 Value($)": "m_2026_05_usd",
        "JUN-26 Value($)": "m_2026_06_usd",
        "JUL-26 Value($)": "m_2026_07_usd",
        "AUG-26 Value($)": "m_2026_08_usd",
        "SEP-26 Value($)": "m_2026_09_usd",
    }

    yr_df = yr_df[["country_dgcis"] + list(yr_map.keys())].rename(columns=yr_map)
    m25_df = m25_df[["country_dgcis"] + list(m25_map.keys())].rename(columns=m25_map)
    m26_df = m26_df[["country_dgcis"] + list(m26_map.keys())].rename(columns=m26_map)

    m25_cols = list(m25_map.values())
    m26_cols = list(m26_map.values())
    yr_cols = list(yr_map.values())
    m25_df["h1_fy2025_26_usd"] = m25_df[m25_cols].sum(axis=1)
    m26_df["h1_fy2026_27_usd"] = m26_df[m26_cols].sum(axis=1)

    exp = yr_df.merge(m25_df, on="country_dgcis", how="outer").merge(m26_df, on="country_dgcis", how="outer")
    all_val_cols = yr_cols + ["h1_fy2025_26_usd", "h1_fy2026_27_usd"] + m25_cols + m26_cols
    for col in all_val_cols:
        exp[col] = exp[col].fillna(0.0)

    # Cross-period mathematical consistency: H1 FY26 <= FY25-26 everywhere
    exceed = exp[exp["h1_fy2025_26_usd"] > exp["fy2025_26_usd"] + 1.0]
    assert len(exceed) == 0, f"Found {len(exceed)} countries where H1 FY26 exports > FY25-26!"

    exp["country_std"] = exp["country_dgcis"].map(standardize_country)
    exp["partner_group"] = exp["country_dgcis"].map(assign_partner_group)

    world_exp_fy26 = exp["fy2025_26_usd"].sum()
    world_exp_h1_27 = exp["h1_fy2026_27_usd"].sum()
    exp["share_world_fy26_pct"] = (exp["fy2025_26_usd"] / world_exp_fy26 * 100).round(3)
    exp["share_world_h1_fy27_pct"] = (exp["h1_fy2026_27_usd"] / world_exp_h1_27 * 100).round(3)

    for col in all_val_cols:
        exp[col.replace("_usd", "_m")] = (exp[col] / 1e6).round(3)

    keep_exp = (
        ["country_dgcis", "country_std", "partner_group", "share_world_fy26_pct", "share_world_h1_fy27_pct"]
        + [c.replace("_usd", "_m") for c in all_val_cols]
    )
    exp_out = exp[keep_exp].sort_values("fy2025_26_m", ascending=False).reset_index(drop=True)
    exp_csv = OUT_DIR / "dgcis_exports_country_totals.csv"
    exp_out.to_csv(exp_csv, index=False)

    # Build unified Trade Balance Summary combining imports + exports
    imp_df = pd.read_csv(IMP_CTRY_FILE)
    periods = [
        ("fy2022_23_m", "FY2022-23"),
        ("fy2023_24_m", "FY2023-24"),
        ("fy2024_25_m", "FY2024-25"),
        ("fy2025_26_m", "FY2025-26"),
        ("h1_fy2025_26_m", "H1 FY26 (Apr-Sep 25)"),
        ("h1_fy2026_27_m", "H1 FY27 (Apr-Sep 26)"),
    ]

    scopes = [
        ("China+HK", lambda df: df["country_dgcis"].isin(["CHINA P RP", "HONG KONG"])),
        ("China_only", lambda df: df["country_dgcis"] == "CHINA P RP"),
        ("Hong_Kong_only", lambda df: df["country_dgcis"] == "HONG KONG"),
        ("ASEAN-5", lambda df: df["partner_group"] == "ASEAN-5"),
        ("East_Asia-3", lambda df: df["partner_group"] == "East Asia-3"),
        ("World", lambda df: pd.Series(True, index=df.index)),
    ]

    # Precompute World totals per period
    world_imp = {p_col: imp_df[p_col].sum() for p_col, _ in periods}
    world_exp = {p_col: exp_out[p_col].sum() for p_col, _ in periods}
    world_bal = {p_col: world_exp[p_col] - world_imp[p_col] for p_col, _ in periods}

    tb_rows = []
    for scope_name, fn in scopes:
        imp_sub = imp_df[fn(imp_df)]
        exp_sub = exp_out[fn(exp_out)]
        for p_col, p_label in periods:
            im = float(imp_sub[p_col].sum())
            ex = float(exp_sub[p_col].sum())
            bal = ex - im
            ratio = (im / ex) if ex > 0 else np.nan
            tb_rows.append(
                {
                    "partner": scope_name,
                    "period": p_label,
                    "imports_usd_m": round(im, 2),
                    "exports_usd_m": round(ex, 2),
                    "trade_balance_usd_m": round(bal, 2),
                    "import_to_export_ratio": round(ratio, 2) if pd.notna(ratio) else np.nan,
                    "share_of_india_imports_pct": round(im / world_imp[p_col] * 100, 2),
                    "share_of_india_exports_pct": round(ex / world_exp[p_col] * 100, 2),
                    "share_of_india_deficit_pct": round(bal / world_bal[p_col] * 100, 2) if scope_name != "World" else 100.0,
                }
            )

    tb_df = pd.DataFrame(tb_rows)
    tb_csv = OUT_DIR / "dgcis_trade_balance_summary.csv"
    tb_df.to_csv(tb_csv, index=False)

    print(f"Wrote {exp_csv.relative_to(REPO_ROOT)} ({len(exp_out)} countries)")
    print(f"Wrote {tb_csv.relative_to(REPO_ROOT)} ({len(tb_df)} rows)\n")
    print("=== TRADE BALANCE SUMMARY (China+HK, China-only, HK-only, World) ===")
    show = tb_df[tb_df["partner"].isin(["China+HK", "China_only", "Hong_Kong_only", "World"])].copy()
    show["imp_B"] = (show["imports_usd_m"] / 1000).round(2)
    show["exp_B"] = (show["exports_usd_m"] / 1000).round(2)
    show["bal_B"] = (show["trade_balance_usd_m"] / 1000).round(2)
    print(
        show[
            [
                "partner",
                "period",
                "imp_B",
                "exp_B",
                "bal_B",
                "import_to_export_ratio",
                "share_of_india_imports_pct",
                "share_of_india_deficit_pct",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
