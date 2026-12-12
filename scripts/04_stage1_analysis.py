"""Run Stage 1 HS6 analysis and export structured tables under `data/processed/analysis/`.

Generates:
- `dependence_summary.csv`: Count & value of HS6 products with China+HK share >80% and >50% (FY23-FY26, H1 FY26/FY27), overall and by folded BEC5 class
- `high_dependence_gt80_fy26.csv`: All HS6 products with China+HK share >= 80% and value >= $50M in FY2025-26
- `top_items_by_bec_class.csv`: Top 25 HS6 items in INT, CAP, CONS (folded & pure) with FY24 rank vs FY26 rank & H1 FY27 YoY
- `surges_fy26_and_h1_fy27.csv`: Top surging HS6 items (FY26 vs FY25 and H1 FY27 vs H1 FY26) by dollar jump and % jump
- `sector_spotlights_hs6.csv`: Summary of candidate spotlight sectors (Electronics, Solar, Pharma APIs, Steel & Aluminium, Fertilisers & Specialty Chemicals, Machinery & Li-ion Batteries, Precious Metals/Gems)
- `asean_rerouting_check.csv`: Products ($50M+ World FY26) where China+HK share shifted alongside ASEAN-5 countries (Vietnam, Malaysia, Thailand, Indonesia, Singapore)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
PROC_DIR = REPO_ROOT / "data" / "processed"
OUT_DIR = PROC_DIR / "analysis"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    hs = pd.read_csv(PROC_DIR / "dgcis_imports_hs6_china_hk_summary.csv", dtype={"hs6": str, "hs4": str, "hs2": str})
    master = pd.read_parquet(PROC_DIR / "dgcis_imports_hs6_master.parquet")

    # ------------------------------------------------------------------
    # 1. Dependence counts & values (>80% and >50% China+HK share)
    # ------------------------------------------------------------------
    periods = ["fy23", "fy24", "fy25", "fy26", "h1_fy26", "h1_fy27"]
    dep_rows = []
    for p in periods:
        val_c = f"cnhk_{p}_m"
        val_w = f"world_{p}_m"
        shr_c = f"cnhk_share_{p}_pct"
        tot_cnhk = hs[val_c].sum()
        for scope_name, df_sub in [
            ("All_HS6", hs),
            ("All_HS6_ex_Ch71", hs[hs["hs2"] != "71"]),
            ("INT_folded", hs[hs["bec5_end_use_folded"] == "INT"]),
            ("CAP_folded", hs[hs["bec5_end_use_folded"] == "CAP"]),
            ("CONS_folded", hs[hs["bec5_end_use_folded"] == "CONS"]),
        ]:
            sub_tot = df_sub[val_c].sum()
            for thresh in [80, 50]:
                # All products above threshold (any positive trade) and material products (>= $10M China+HK)
                m_all = (df_sub[val_c] > 0) & (df_sub[shr_c] >= thresh)
                m_10m = (df_sub[val_c] >= 10.0) & (df_sub[shr_c] >= thresh)
                m_50m = (df_sub[val_c] >= 50.0) & (df_sub[shr_c] >= thresh)
                dep_rows.append(
                    {
                        "period": p,
                        "scope": scope_name,
                        "threshold_pct": thresh,
                        "n_products_all": int(m_all.sum()),
                        "value_all_usd_m": round(float(df_sub.loc[m_all, val_c].sum()), 2),
                        "share_of_scope_pct": round(float(df_sub.loc[m_all, val_c].sum() / sub_tot * 100), 2) if sub_tot > 0 else 0.0,
                        "share_of_total_cnhk_pct": round(float(df_sub.loc[m_all, val_c].sum() / tot_cnhk * 100), 2),
                        "n_products_ge10m": int(m_10m.sum()),
                        "value_ge10m_usd_m": round(float(df_sub.loc[m_10m, val_c].sum()), 2),
                        "n_products_ge50m": int(m_50m.sum()),
                        "value_ge50m_usd_m": round(float(df_sub.loc[m_50m, val_c].sum()), 2),
                    }
                )
    dep_df = pd.DataFrame(dep_rows)
    dep_df.to_csv(OUT_DIR / "dependence_summary.csv", index=False)

    # High-dependence list (>=80% share and >=$50M in FY26)
    gt80 = hs[(hs["cnhk_share_fy26_pct"] >= 80.0) & (hs["cnhk_fy26_m"] >= 50.0)].sort_values("cnhk_fy26_m", ascending=False)
    gt80_cols = [
        "hs6", "hs2", "bec5_end_use", "bec5_end_use_folded", "hs6_desc_unsd", "desc_dgcis",
        "china_fy26_m", "hk_fy26_m", "cnhk_fy24_m", "cnhk_fy26_m", "world_fy26_m",
        "cnhk_share_fy24_pct", "cnhk_share_fy26_pct", "cnhk_h1_fy26_m", "cnhk_h1_fy27_m",
        "cnhk_share_h1_fy27_pct", "cnhk_yoy_fy26_vs_fy25_pct", "cnhk_yoy_h1_fy27_vs_h1_fy26_pct",
    ]
    gt80[gt80_cols].to_csv(OUT_DIR / "high_dependence_gt80_fy26.csv", index=False)

    # ------------------------------------------------------------------
    # 2. Top 25 items by BEC5 folded class (with FY24 rank vs FY26 rank)
    # ------------------------------------------------------------------
    top_frames = []
    for cls in ["INT", "CAP", "CONS"]:
        sub = hs[hs["bec5_end_use_folded"] == cls].copy()
        sub["rank_fy24"] = sub["cnhk_fy24_m"].rank(ascending=False, method="min").astype(int)
        sub["rank_fy26"] = sub["cnhk_fy26_m"].rank(ascending=False, method="min").astype(int)
        sub["rank_change_24_to_26"] = sub["rank_fy24"] - sub["rank_fy26"]
        sub["cnhk_delta_26_vs_24_m"] = (sub["cnhk_fy26_m"] - sub["cnhk_fy24_m"]).round(2)
        top25 = sub.sort_values("cnhk_fy26_m", ascending=False).head(25)
        top_frames.append(
            top25[
                [
                    "bec5_end_use_folded", "bec5_end_use", "rank_fy26", "rank_fy24", "rank_change_24_to_26",
                    "hs6", "hs6_desc_unsd", "desc_dgcis",
                    "china_fy26_m", "hk_fy26_m", "cnhk_fy24_m", "cnhk_fy25_m", "cnhk_fy26_m",
                    "cnhk_delta_26_vs_24_m", "cnhk_share_fy24_pct", "cnhk_share_fy26_pct",
                    "cnhk_h1_fy26_m", "cnhk_h1_fy27_m", "cnhk_yoy_h1_fy27_vs_h1_fy26_pct",
                ]
            ]
        )
    top_df = pd.concat(top_frames, ignore_index=True)
    top_df.to_csv(OUT_DIR / "top_items_by_bec_class.csv", index=False)

    # ------------------------------------------------------------------
    # 3. Surges: FY26 vs FY25 and H1 FY27 vs H1 FY26
    # ------------------------------------------------------------------
    surge = hs.copy()
    surge["delta_fy26_vs_fy25_m"] = (surge["cnhk_fy26_m"] - surge["cnhk_fy25_m"]).round(2)
    surge["delta_h1_27_vs_26_m"] = (surge["cnhk_h1_fy27_m"] - surge["cnhk_h1_fy26_m"]).round(2)
    surge["share_chg_fy26_vs_fy24_pp"] = (surge["cnhk_share_fy26_pct"] - surge["cnhk_share_fy24_pct"]).round(2)

    s_fy26 = surge[surge["cnhk_fy26_m"] >= 100.0].sort_values("delta_fy26_vs_fy25_m", ascending=False).head(30).copy()
    s_fy26["window"] = "FY26_vs_FY25_top_dollar_jump"
    s_h1 = surge[surge["cnhk_h1_fy27_m"] >= 50.0].sort_values("delta_h1_27_vs_26_m", ascending=False).head(30).copy()
    s_h1["window"] = "H1_FY27_vs_H1_FY26_top_dollar_jump"
    s_pct_h1 = surge[(surge["cnhk_h1_fy27_m"] >= 100.0) & (surge["cnhk_h1_fy26_m"] >= 10.0)].sort_values(
        "cnhk_yoy_h1_fy27_vs_h1_fy26_pct", ascending=False
    ).head(30).copy()
    s_pct_h1["window"] = "H1_FY27_vs_H1_FY26_top_pct_jump_ge100m"

    surge_cols = [
        "window", "hs6", "hs2", "bec5_end_use_folded", "hs6_desc_unsd",
        "china_fy26_m", "hk_fy26_m", "cnhk_fy25_m", "cnhk_fy26_m", "delta_fy26_vs_fy25_m", "cnhk_yoy_fy26_vs_fy25_pct",
        "cnhk_h1_fy26_m", "cnhk_h1_fy27_m", "delta_h1_27_vs_26_m", "cnhk_yoy_h1_fy27_vs_h1_fy26_pct",
        "cnhk_share_fy24_pct", "cnhk_share_fy26_pct", "cnhk_share_h1_fy27_pct",
    ]
    pd.concat([s_fy26[surge_cols], s_h1[surge_cols], s_pct_h1[surge_cols]], ignore_index=True).to_csv(
        OUT_DIR / "surges_fy26_and_h1_fy27.csv", index=False
    )

    # ------------------------------------------------------------------
    # 4. Candidate Sector Spotlights (HS6 mapping)
    # ------------------------------------------------------------------
    def tag_sector(row: pd.Series) -> str:
        h6, h4, h2 = row["hs6"], row["hs4"], row["hs2"]
        if h6 in {"854142", "854143", "854140"}:
            return "Solar cells & modules (854142/43)"
        if h6 in {"850760"} or h4 == "8507":
            return "Lithium-ion & accumulators (8507)"
        if h4 in {"8517", "8542", "8524", "8534", "8471", "8473", "8541", "8504", "8532", "8533", "8536", "8525", "8529"}:
            return "Electronics & ICT supply chain"
        if h2 == "29" and (h4 in {"2941", "2933", "2934", "2937", "2936", "2939", "2922", "2924", "2935"}):
            return "Pharma APIs & organic intermediates"
        if h2 == "30":
            return "Pharmaceuticals (Ch 30)"
        if h2 in {"72", "73", "76"}:
            return "Iron, steel & aluminium (Ch 72/73/76)"
        if h2 == "31":
            return "Fertilisers (Ch 31)"
        if h2 in {"28", "29", "38", "39"}:
            return "Other chemicals & plastics (Ch 28/29/38/39)"
        if h2 == "84":
            return "Industrial machinery (Ch 84 ex-8471/73)"
        if h2 == "85":
            return "Other electrical equipment (Ch 85)"
        if h2 == "71":
            return "Precious metals & gems (Ch 71 - HK bullion/diamonds)"
        return "All other sectors"

    hs_sec = hs.copy()
    hs_sec["spotlight_sector"] = hs_sec.apply(tag_sector, axis=1)
    sec_cols = [
        "china_fy24_m", "hk_fy24_m", "cnhk_fy24_m", "world_fy24_m",
        "china_fy26_m", "hk_fy26_m", "cnhk_fy26_m", "world_fy26_m",
        "cnhk_h1_fy26_m", "cnhk_h1_fy27_m", "world_h1_fy26_m", "world_h1_fy27_m",
        "asean5_fy24_m", "asean5_fy26_m",
    ]
    sec = hs_sec.groupby("spotlight_sector", as_index=False)[sec_cols].sum()
    sec["cnhk_share_fy24_pct"] = (sec["cnhk_fy24_m"] / sec["world_fy24_m"] * 100).round(2)
    sec["cnhk_share_fy26_pct"] = (sec["cnhk_fy26_m"] / sec["world_fy26_m"] * 100).round(2)
    sec["cnhk_share_h1_fy27_pct"] = (sec["cnhk_h1_fy27_m"] / sec["world_h1_fy27_m"] * 100).round(2)
    sec["cnhk_chg_fy26_vs_fy24_pct"] = ((sec["cnhk_fy26_m"] / sec["cnhk_fy24_m"] - 1) * 100).round(1)
    sec["cnhk_h1_yoy_pct"] = ((sec["cnhk_h1_fy27_m"] / sec["cnhk_h1_fy26_m"] - 1) * 100).round(1)
    sec = sec.sort_values("cnhk_fy26_m", ascending=False).reset_index(drop=True)
    sec.to_csv(OUT_DIR / "sector_spotlights_hs6.csv", index=False)

    # ------------------------------------------------------------------
    # 5. ASEAN-5 Rerouting Check (country-level detail for material HS6)
    # ------------------------------------------------------------------
    # Material HS6 where World >= $100M in FY26 and either China+HK or ASEAN-5 is >= $20M
    asean_c = ["VIETNAM SOC REP", "MALAYSIA", "THAILAND", "INDONESIA", "SINGAPORE"]
    m_asean = master[master["country_dgcis"].isin(asean_c)]
    piv_24 = m_asean.pivot_table(index="hs6", columns="country_std", values="fy2023_24_usd", aggfunc="sum", fill_value=0) / 1e6
    piv_26 = m_asean.pivot_table(index="hs6", columns="country_std", values="fy2025_26_usd", aggfunc="sum", fill_value=0) / 1e6
    piv_24.columns = [f"{c.lower()}_fy24_m" for c in piv_24.columns]
    piv_26.columns = [f"{c.lower()}_fy26_m" for c in piv_26.columns]

    reroute = hs[
        (hs["world_fy26_m"] >= 100.0) & ((hs["cnhk_fy24_m"] >= 20.0) | (hs["cnhk_fy26_m"] >= 20.0) | (hs["asean5_fy26_m"] >= 50.0))
    ].copy()
    reroute["cnhk_share_chg_24_26_pp"] = (reroute["cnhk_share_fy26_pct"] - reroute["cnhk_share_fy24_pct"]).round(2)
    reroute["asean5_share_chg_24_26_pp"] = (reroute["asean5_share_fy26_pct"] - reroute["asean5_share_fy24_pct"]).round(2)
    reroute["asean5_delta_24_26_m"] = (reroute["asean5_fy26_m"] - reroute["asean5_fy24_m"]).round(2)
    reroute = reroute.merge(piv_24.round(2), on="hs6", how="left").merge(piv_26.round(2), on="hs6", how="left").fillna(0)

    # Flag classic rerouting signal: China+HK share fell >= 3pp AND ASEAN-5 share rose >= 3pp (or ASEAN-5 surged >= $100M)
    reroute["rerouting_flag"] = (reroute["cnhk_share_chg_24_26_pp"] <= -3.0) & (reroute["asean5_share_chg_24_26_pp"] >= 3.0)
    reroute_out = reroute[reroute["rerouting_flag"] | (reroute["asean5_delta_24_26_m"] >= 150.0)].sort_values(
        "asean5_delta_24_26_m", ascending=False
    )
    reroute_cols = [
        "hs6", "hs2", "bec5_end_use_folded", "rerouting_flag", "hs6_desc_unsd",
        "world_fy24_m", "world_fy26_m",
        "cnhk_fy24_m", "cnhk_fy26_m", "cnhk_share_fy24_pct", "cnhk_share_fy26_pct", "cnhk_share_chg_24_26_pp",
        "asean5_fy24_m", "asean5_fy26_m", "asean5_delta_24_26_m", "asean5_share_fy24_pct", "asean5_share_fy26_pct", "asean5_share_chg_24_26_pp",
        "vietnam_fy26_m", "malaysia_fy26_m", "thailand_fy26_m", "indonesia_fy26_m", "singapore_fy26_m",
    ]
    reroute_out[reroute_cols].to_csv(OUT_DIR / "asean_rerouting_check.csv", index=False)

    # Print crisp executive console summary
    print("=== 1. DEPENDENCE SUMMARY (All HS6, China+HK share) ===")
    d_all = dep_df[dep_df["scope"].isin(["All_HS6", "All_HS6_ex_Ch71"])]
    print(d_all[["scope", "period", "threshold_pct", "n_products_all", "value_all_usd_m", "share_of_scope_pct", "n_products_ge50m"]].to_string(index=False))

    print("\n=== 2. CANDIDATE SECTOR SPOTLIGHTS (FY24 -> FY26 -> H1 FY27, USD M) ===")
    print(sec[["spotlight_sector", "cnhk_fy24_m", "cnhk_fy26_m", "cnhk_chg_fy26_vs_fy24_pct", "cnhk_share_fy26_pct", "cnhk_h1_fy27_m", "cnhk_h1_yoy_pct", "asean5_fy26_m"]].to_string(index=False))

    print("\n=== 3. TOP 10 SURGES IN FY26 vs FY25 (USD M jump) ===")
    print(s_fy26[["hs6", "bec5_end_use_folded", "cnhk_fy25_m", "cnhk_fy26_m", "delta_fy26_vs_fy25_m", "cnhk_share_fy26_pct", "hs6_desc_unsd"]].head(10).assign(hs6_desc_unsd=lambda d: d["hs6_desc_unsd"].str[:55]).to_string(index=False))

    print("\n=== 4. TOP 10 SURGES IN H1 FY27 vs H1 FY26 (USD M jump) ===")
    print(s_h1[["hs6", "bec5_end_use_folded", "cnhk_h1_fy26_m", "cnhk_h1_fy27_m", "delta_h1_27_vs_26_m", "cnhk_yoy_h1_fy27_vs_h1_fy26_pct", "hs6_desc_unsd"]].head(10).assign(hs6_desc_unsd=lambda d: d["hs6_desc_unsd"].str[:55]).to_string(index=False))

    print("\n=== 5. TOP 12 ASEAN-5 REROUTING SIGNALS (China+HK share down >=3pp & ASEAN-5 share up >=3pp) ===")
    rr_true = reroute_out[reroute_out["rerouting_flag"]].head(12)
    print(rr_true[["hs6", "world_fy26_m", "cnhk_share_fy24_pct", "cnhk_share_fy26_pct", "asean5_share_fy24_pct", "asean5_share_fy26_pct", "asean5_delta_24_26_m", "hs6_desc_unsd"]].assign(hs6_desc_unsd=lambda d: d["hs6_desc_unsd"].str[:45]).to_string(index=False))


if __name__ == "__main__":
    main()
