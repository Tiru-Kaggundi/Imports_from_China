"""Stage 2 HS8 unit-value, price-dumping, and trade-remedy verification analysis.

Inputs:
- `data/processed/dgcis_imports_hs8_selected_master.parquet`
- `data/processed/hs8_stage2_slice.csv`

Outputs (under `data/processed/analysis/`):
- `hs8_penicillin_mip_monthly.csv`
- `hs8_steel_safeguard_prices.csv`
- `hs8_petrochem_post_qco_benchmarks.csv`
- `hs8_solar_rerouting_prices.csv`
- `hs8_electronics_and_liion_decomposition.csv`
- `hs8_dumping_scanner_all.csv`
- `stage2_tables_for_post.md`
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
PROC_DIR = REPO_ROOT / "data" / "processed"
AN_DIR = PROC_DIR / "analysis"
AN_DIR.mkdir(parents=True, exist_ok=True)


def safe_div(num: pd.Series | float, den: pd.Series | float) -> pd.Series | float:
    return np.where(den > 0, num / den, np.nan)


def main() -> None:
    m = pd.read_parquet(PROC_DIR / "dgcis_imports_hs8_selected_master.parquet")
    sl = pd.read_csv(PROC_DIR / "hs8_stage2_slice.csv", dtype={"hs8": str, "hs6": str, "hs4": str})

    # ------------------------------------------------------------------
    # 1. Penicillin / 6-APA / Amoxicillin MIP Monthly Verification
    # ------------------------------------------------------------------
    mip_meta = {
        "29411010": ("Penicillin-G & salts", 2216, round(2216 / 94.0, 2)),
        "29411030": ("Amoxicillin & salts", 2733, round(2733 / 94.0, 2)),
        "29411050": ("6-APA", 3405, round(3405 / 94.0, 2)),
        "29411090": ("Other penicillins (control)", None, None),
    }
    mip_rows = []
    for h8, (name, inr_floor, usd_floor) in mip_meta.items():
        sub = sl[(sl["hs8"] == h8) & (sl["is_china_hk"])]
        for yr_f, tag in [("2025", "H1_FY26"), ("2026", "H1_FY27")]:
            for mo in ["04", "05", "06", "07", "08", "09"]:
                val = float(sub[f"m_{yr_f}_{mo}_usd"].sum())
                qty = float(sub[f"m_{yr_f}_{mo}_qty"].sum())
                mip_rows.append(
                    {
                        "hs8": h8,
                        "product": name,
                        "period_group": tag,
                        "month": f"{yr_f}-{mo}",
                        "cnhk_usd_m": round(val / 1e6, 3),
                        "cnhk_qty_mt": round(qty / 1000.0, 2),
                        "cnhk_uv_usd_kg": round(val / qty, 2) if qty > 0 else np.nan,
                        "mip_floor_inr_kg": inr_floor,
                        "mip_floor_approx_usd_kg": usd_floor,
                    }
                )
    mip_df = pd.DataFrame(mip_rows)
    mip_df.to_csv(AN_DIR / "hs8_penicillin_mip_monthly.csv", index=False)

    # ------------------------------------------------------------------
    # 2. Flat Steel Safeguard & Vietnam ADD Verification (USD/MT)
    # ------------------------------------------------------------------
    steel_h6 = ["720836", "720837", "720838", "720839", "720851", "720918", "721061", "721070", "722511", "722540"]
    st = sl[(sl["hs6"].isin(steel_h6)) & (sl["is_china_hk"])].groupby(
        ["hs8", "hs6", "desc_dgcis"], as_index=False
    )[
        ["fy2023_24_usd", "fy2023_24_qty", "fy2025_26_usd", "fy2025_26_qty",
         "h1_fy2025_26_usd", "h1_fy2025_26_qty", "h1_fy2026_27_usd", "h1_fy2026_27_qty"]
    ].sum()
    for t in ["fy2023_24", "fy2025_26", "h1_fy2025_26", "h1_fy2026_27"]:
        st[f"{t}_m"] = st[f"{t}_usd"] / 1e6
        st[f"{t}_mt"] = st[f"{t}_qty"] / 1000.0
        st[f"{t}_usd_mt"] = safe_div(st[f"{t}_usd"], st[f"{t}_qty"]) * 1000.0
    st["qty_h1_yoy_pct"] = (safe_div(st["h1_fy2026_27_qty"], st["h1_fy2025_26_qty"]) - 1) * 100
    st["uv_h1_yoy_pct"] = (safe_div(st["h1_fy2026_27_usd_mt"], st["h1_fy2025_26_usd_mt"]) - 1) * 100

    # Map CBIC 02/2025-Customs (SG) CIF floor benchmarks
    floor_map = {
        "720836": 675, "720837": 675, "720838": 675, "720839": 675,
        "720851": 695, "720918": 824, "721061": 861, "721070": 964,
        "722511": np.nan, "722540": 695,
    }
    st["sg_cif_floor_usd_mt"] = st["hs6"].map(floor_map)
    st = st[st["h1_fy2026_27_m"] >= 5.0].sort_values("h1_fy2026_27_m", ascending=False)
    st.to_csv(AN_DIR / "hs8_steel_safeguard_prices.csv", index=False)

    # ------------------------------------------------------------------
    # 3. Post-QCO Petrochemicals: China vs Benchmarks (USD/MT)
    # ------------------------------------------------------------------
    petro_map = {"29025000": "Styrene", "29173600": "Terephthalic Acid (PTA)", "39021000": "Polypropylene"}
    pet = sl[sl["hs8"].isin(petro_map)].copy()
    pet["product"] = pet["hs8"].map(petro_map)
    for t in ["fy2023_24", "fy2025_26", "h1_fy2025_26", "h1_fy2026_27"]:
        pet[f"{t}_m"] = pet[f"{t}_usd"] / 1e6
        pet[f"{t}_mt"] = pet[f"{t}_qty"] / 1000.0
        pet[f"{t}_usd_mt"] = safe_div(pet[f"{t}_usd"], pet[f"{t}_qty"]) * 1000.0
    pet_out = pet[(pet["h1_fy2026_27_m"] >= 2.0) | (pet["fy2025_26_m"] >= 10.0)][
        ["hs8", "product", "country_std", "partner_group", "fy2025_26_m", "h1_fy2025_26_m", "h1_fy2026_27_m",
         "h1_fy2026_27_mt", "fy2023_24_usd_mt", "h1_fy2025_26_usd_mt", "h1_fy2026_27_usd_mt"]
    ].sort_values(["hs8", "h1_fy2026_27_m"], ascending=[True, False])
    pet_out.to_csv(AN_DIR / "hs8_petrochem_post_qco_benchmarks.csv", index=False)

    # ------------------------------------------------------------------
    # 4. Solar Stack Rerouting & Tariff-Arbitrage Prices
    # ------------------------------------------------------------------
    solar_specs = [
        ("85414200", "Solar PV Cells (unassembled)", 1.0, "USD/cell"),
        ("85414300", "Solar PV Modules (assembled)", 1.0, "USD/module"),
        ("70071900", "Tempered Solar Glass", 1.0, "USD/SQM"),
        ("76109030", "Solar Alu Frames (profiles)", 1000.0, "USD/MT"),
        ("76169990", "Solar Alu Frames (other articles)", 1000.0, "USD/MT"),
        ("39201099", "EVA/PE Solar Encapsulant Film", 1000.0, "USD/MT"),
    ]
    sol_rows = []
    for h8, lbl, scale, ustr in solar_specs:
        sub = sl[sl["hs8"] == h8]
        for _, r in sub.iterrows():
            if r["h1_fy2026_27_usd"] < 2e6 and r["fy2025_26_usd"] < 10e6:
                continue
            sol_rows.append(
                {
                    "hs8": h8,
                    "product": lbl,
                    "price_unit": ustr,
                    "country_std": r["country_std"],
                    "partner_group": r["partner_group"],
                    "fy24_m": round(r["fy2023_24_usd"] / 1e6, 2),
                    "fy26_m": round(r["fy2025_26_usd"] / 1e6, 2),
                    "h1_26_m": round(r["h1_fy2025_26_usd"] / 1e6, 2),
                    "h1_27_m": round(r["h1_fy2026_27_usd"] / 1e6, 2),
                    "fy24_uv": round((r["fy2023_24_usd"] / r["fy2023_24_qty"]) * scale, 3) if r["fy2023_24_qty"] > 0 else np.nan,
                    "h1_26_uv": round((r["h1_fy2025_26_usd"] / r["h1_fy2025_26_qty"]) * scale, 3) if r["h1_fy2025_26_qty"] > 0 else np.nan,
                    "h1_27_uv": round((r["h1_fy2026_27_usd"] / r["h1_fy2026_27_qty"]) * scale, 3) if r["h1_fy2026_27_qty"] > 0 else np.nan,
                }
            )
    sol_df = pd.DataFrame(sol_rows).sort_values(["hs8", "h1_27_m"], ascending=[True, False])
    sol_df.to_csv(AN_DIR / "hs8_solar_rerouting_prices.csv", index=False)

    # ------------------------------------------------------------------
    # 5. Electronics, Li-ion, Silicon Wafers & EV Volume-vs-Price Decomposition
    # ------------------------------------------------------------------
    decomp_codes = {
        "85423200": ("Memory ICs", "NOS"),
        "85177990": ("Phone parts (excl. PCBA)", "NOS"),
        "85177910": ("Populated PCBs (PCBA)", "NOS"),
        "85423100": ("Processors & controllers", "NOS"),
        "85076000": ("Lithium-ion batteries", "NOS"),
        "84713010": ("Laptops / personal PCs", "NOS"),
        "84713090": ("Other portable PCs / tablets", "NOS"),
        "85241220": ("Bare OLED panels (phones)", "NOS"),
        "85249220": ("OLED modules w/ drivers (phones)", "NOS"),
        "85241230": ("Bare OLED panels (TVs)", "NOS"),
        "85249120": ("LCD modules (phones)", "NOS"),
        "85249130": ("LCD modules (TVs)", "NOS"),
        "38180010": ("Undiffused silicon wafers", "KGS"),
        "87038030": ("Battery electric cars", "NOS"),
        "87116020": ("Electric scooters", "NOS"),
        "84479020": ("Embroidery machines", "NOS"),
        "85051190": ("Metal permanent magnets (other)", "KGS"),
        "87141090": ("Motorcycle parts", "KGS"),
        "29411010": ("Penicillin-G (MIP)", "KGS"),
        "29411050": ("6-APA (MIP)", "KGS"),
        "85414200": ("Solar PV cells (ALMM List-II)", "NOS"),
    }
    m25 = ["2025_04", "2025_05", "2025_06", "2025_07", "2025_08", "2025_09"]
    m26 = ["2026_04", "2026_05", "2026_06", "2026_07", "2026_08", "2026_09"]
    sum_cols = (
        ["fy2023_24_usd", "fy2023_24_qty", "fy2025_26_usd", "fy2025_26_qty",
         "h1_fy2025_26_usd", "h1_fy2025_26_qty", "h1_fy2026_27_usd", "h1_fy2026_27_qty"]
        + [f"m_{mo}_usd" for mo in m25 + m26]
        + [f"m_{mo}_qty" for mo in m25 + m26]
    )
    sub_m = m[(m["hs8"].isin(decomp_codes)) & (m["is_china_hk"])].groupby("hs8", as_index=False)[sum_cols].sum()
    sub_m["label"] = sub_m["hs8"].map(lambda x: decomp_codes[x][0])
    sub_m["unit"] = sub_m["hs8"].map(lambda x: decomp_codes[x][1])
    for t in ["fy2023_24", "fy2025_26", "h1_fy2025_26", "h1_fy2026_27"]:
        sub_m[f"{t}_m"] = sub_m[f"{t}_usd"] / 1e6
        sub_m[f"{t}_uv"] = safe_div(sub_m[f"{t}_usd"], sub_m[f"{t}_qty"])
    sub_m["val_h1_yoy_pct"] = (safe_div(sub_m["h1_fy2026_27_usd"], sub_m["h1_fy2025_26_usd"]) - 1) * 100
    sub_m["qty_h1_yoy_pct"] = (safe_div(sub_m["h1_fy2026_27_qty"], sub_m["h1_fy2025_26_qty"]) - 1) * 100
    sub_m["uv_h1_yoy_pct"] = (safe_div(sub_m["h1_fy2026_27_uv"], sub_m["h1_fy2025_26_uv"]) - 1) * 100
    sub_m["uv_26v24_pct"] = (safe_div(sub_m["fy2025_26_uv"], sub_m["fy2023_24_uv"]) - 1) * 100

    # Monthly-median quantities & unit values (robust to single-month DGCI&S quantity glitches)
    med_uv_26, med_uv_27, med_q_26, med_q_27 = [], [], [], []
    for _, row in sub_m.iterrows():
        u25 = [row[f"m_{mo}_usd"] / row[f"m_{mo}_qty"] for mo in m25 if row[f"m_{mo}_qty"] > 0]
        u26 = [row[f"m_{mo}_usd"] / row[f"m_{mo}_qty"] for mo in m26 if row[f"m_{mo}_qty"] > 0]
        q25 = [row[f"m_{mo}_qty"] for mo in m25]
        q26 = [row[f"m_{mo}_qty"] for mo in m26]
        med_uv_26.append(float(np.median(u25)) if u25 else np.nan)
        med_uv_27.append(float(np.median(u26)) if u26 else np.nan)
        med_q_26.append(float(np.median(q25)) if q25 else np.nan)
        med_q_27.append(float(np.median(q26)) if q26 else np.nan)
    sub_m["med_uv_h1_26"] = med_uv_26
    sub_m["med_uv_h1_27"] = med_uv_27
    sub_m["med_uv_h1_yoy_pct"] = (safe_div(sub_m["med_uv_h1_27"], sub_m["med_uv_h1_26"]) - 1) * 100
    sub_m["med_qty_h1_yoy_pct"] = (safe_div(pd.Series(med_q_27), pd.Series(med_q_26)) - 1) * 100
    sub_m = sub_m.sort_values("h1_fy2026_27_m", ascending=False)
    sub_m.to_csv(AN_DIR / "hs8_electronics_and_liion_decomposition.csv", index=False)

    # ------------------------------------------------------------------
    # 6. Economy-Wide HS8 Dumping Scanner (All 10,757 HS8 codes, uniform unit)
    # ------------------------------------------------------------------
    cnhk = m[(m["is_china_hk"]) & (~m["unit_changed_flag"]) & (m["unit_latest"] != "")].copy()
    g = cnhk.groupby(["hs8", "hs6", "desc_dgcis", "unit_latest", "bec5_end_use_folded"], as_index=False)[
        ["fy2023_24_usd", "fy2023_24_qty", "fy2025_26_usd", "fy2025_26_qty",
         "h1_fy2025_26_usd", "h1_fy2025_26_qty", "h1_fy2026_27_usd", "h1_fy2026_27_qty"]
    ].sum()
    for t in ["fy2023_24", "fy2025_26", "h1_fy2025_26", "h1_fy2026_27"]:
        g[f"{t}_m"] = g[f"{t}_usd"] / 1e6
        g[f"{t}_uv"] = safe_div(g[f"{t}_usd"], g[f"{t}_qty"])
    g["qty_h1_yoy_pct"] = (safe_div(g["h1_fy2026_27_qty"], g["h1_fy2025_26_qty"]) - 1) * 100
    g["uv_h1_yoy_pct"] = (safe_div(g["h1_fy2026_27_uv"], g["h1_fy2025_26_uv"]) - 1) * 100
    g["qty_26v24_pct"] = (safe_div(g["fy2025_26_qty"], g["fy2023_24_qty"]) - 1) * 100
    g["uv_26v24_pct"] = (safe_div(g["fy2025_26_uv"], g["fy2023_24_uv"]) - 1) * 100

    d_h1 = g[(g["h1_fy2026_27_m"] >= 40) & (g["qty_h1_yoy_pct"] >= 25) & (g["uv_h1_yoy_pct"] <= -15)].copy()
    d_h1["screen"] = "H1_FY27_vs_H1_FY26"
    d_fy = g[(g["fy2025_26_m"] >= 100) & (g["qty_26v24_pct"] >= 30) & (g["uv_26v24_pct"] <= -15)].copy()
    d_fy["screen"] = "FY26_vs_FY24"
    dump_all = pd.concat([d_h1.sort_values("h1_fy2026_27_m", ascending=False), d_fy.sort_values("fy2025_26_m", ascending=False)], ignore_index=True)
    dump_all.to_csv(AN_DIR / "hs8_dumping_scanner_all.csv", index=False)

    # ------------------------------------------------------------------
    # 7. Formatted Stage 2 Markdown Tables
    # ------------------------------------------------------------------
    md = [
        "# Stage 2 HS8 Formatted Tables (Unit Values, Dumping Signals & Trade-Remedy Verification)",
        "",
        "Generated by `scripts/08_stage2_hs8_analysis.py`.",
        "",
        "## Table S1: Volume vs Unit-Price Decomposition (China+HK, H1 FY27 vs H1 FY26)",
        "",
        "| HS8 | Product | Unit | H1 FY26 ($M) | H1 FY27 ($M) | Val YoY | Qty YoY | UV H1 FY26 | UV H1 FY27 | UV YoY |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for _, r in sub_m.iterrows():
        md.append(
            f"| `{r['hs8']}` | {r['label']} | {r['unit']} | {r['h1_fy2025_26_m']:,.1f} | **{r['h1_fy2026_27_m']:,.1f}** | "
            f"{r['val_h1_yoy_pct']:+.1f}% | **{r['qty_h1_yoy_pct']:+.1f}%** | ${r['h1_fy2025_26_uv']:,.2f} | "
            f"${r['h1_fy2026_27_uv']:,.2f} | **{r['uv_h1_yoy_pct']:+.1f}%** |"
        )

    md.extend([
        "",
        "## Table S2: Flat Steel Safeguard CIF Floor Test (China+HK, H1 FY27, USD/MT)",
        "",
        "| HS8 | Product | H1 FY26 ($M) | H1 FY27 ($M) | Qty YoY | China UV FY24 | China UV H1'27 | CBIC SG Floor | Status |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|",
    ])
    for _, r in st.head(10).iterrows():
        fl = f"${r['sg_cif_floor_usd_mt']:.0f}" if pd.notna(r["sg_cif_floor_usd_mt"]) else "Exempt (CRGO)"
        uv27 = r["h1_fy2026_27_usd_mt"]
        if pd.isna(r["sg_cif_floor_usd_mt"]):
            stat = "Excluded specialty"
        elif uv27 >= r["sg_cif_floor_usd_mt"]:
            stat = "Above CIF floor (SG-exempt)"
        else:
            stat = "Below floor (pays 11.5% SG)"
        md.append(
            f"| `{r['hs8']}` | {r['desc_dgcis'][:36]} | {r['h1_fy2025_26_m']:,.1f} | **{r['h1_fy2026_27_m']:,.1f}** | "
            f"{r['qty_h1_yoy_pct']:+.0f}% | ${r['fy2023_24_usd_mt']:,.0f} | **${uv27:,.0f}** | {fl} | {stat} |"
        )

    md.extend([
        "",
        "## Table S3: Post-QCO Petrochemicals — China vs Non-China Landed Prices (H1 FY27, USD/MT)",
        "",
        "| Product | Country | H1 FY26 ($M) | H1 FY27 ($M) | H1 FY26 ($/MT) | H1 FY27 ($/MT) |",
        "|---|---|---:|---:|---:|---:|",
    ])
    for _, r in pet_out[pet_out["h1_fy2026_27_m"] >= 10].iterrows():
        u26 = f"${r['h1_fy2025_26_usd_mt']:,.0f}" if pd.notna(r["h1_fy2025_26_usd_mt"]) else "—"
        bold = "**" if r["country_std"] == "China" else ""
        md.append(
            f"| {r['product']} | {bold}{r['country_std']}{bold} | {r['h1_fy2025_26_m']:,.1f} | {bold}{r['h1_fy2026_27_m']:,.1f}{bold} | "
            f"{u26} | {bold}${r['h1_fy2026_27_usd_mt']:,.0f}{bold} |"
        )

    out_md = AN_DIR / "stage2_tables_for_post.md"
    out_md.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Wrote 6 Stage 2 CSVs and {out_md}")
    print(f"Dumping screen counts: H1_FY27={len(d_h1)}, FY26_vs_FY24={len(d_fy)}")


if __name__ == "__main__":
    main()
