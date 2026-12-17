"""Generate 3 publication-grade 300-dpi Stage 2 HS8 figures (`figures/10_*.png` to `12_*.png`).

Matches the exact Indian Westerlies visual system from `scripts/06_figures.py`.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
AN_DIR = REPO_ROOT / "data" / "processed" / "analysis"
PROC_DIR = REPO_ROOT / "data" / "processed"
FIG_DIR = REPO_ROOT / "figures"

NAVY = "#1F4E79"
TEAL = "#2E8B57"
CORAL = "#C0392B"
AMBER = "#D97706"
SLATE = "#64748B"
GRID_COL = "#CBD5E1"
DARK_TEXT = "#0F172A"


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
            "text.parse_math": False,
            "axes.edgecolor": "#94A3B8",
            "axes.linewidth": 0.8,
            "axes.titlesize": 11.8,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.0,
            "xtick.labelsize": 9.2,
            "ytick.labelsize": 9.2,
            "legend.frameon": False,
            "legend.fontsize": 8.9,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "text.color": DARK_TEXT,
            "axes.labelcolor": DARK_TEXT,
            "xtick.color": "#334155",
            "ytick.color": "#334155",
        }
    )


def clean_axes(ax: plt.Axes, grid_axis: str = "x") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=grid_axis, linestyle="--", linewidth=0.6, color=GRID_COL, alpha=0.8)
    ax.set_axisbelow(True)


def add_header_footer(fig: plt.Figure, title: str, subtitle: str, source: str, title_size: float = 13.4) -> None:
    fig.text(0.035, 0.968, title, fontsize=title_size, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.035, 0.922, subtitle, fontsize=9.8, color="#475569", va="top")
    fig.text(0.035, 0.014, source, fontsize=8.2, color=SLATE, va="bottom")


def fig10_volume_vs_price(decomp: pd.DataFrame) -> None:
    """Two-panel Volume vs Unit-Price decomposition across 12 clean HS8 lines (monthly medians, H1 FY27 vs H1 FY26)."""
    order = [
        ("85423200", "Memory ICs ($5.3B)"),
        ("85177990", "Phone parts ex-PCBA* ($7.9B)"),
        ("85076000", "Lithium-ion batteries ($3.4B)"),
        ("84713010", "Laptops / PCs ($2.5B; IMS)"),
        ("85177910", "Populated PCBs / PCBA ($0.25B)"),
        ("85414200", "Solar PV cells ($0.32B; ALMM)"),
        ("29411010", "Penicillin-G ($14M; MIP)"),
        ("29411050", "6-APA ($71M; MIP)"),
        ("87038030", "Battery electric cars ($261M)"),
        ("85241230", "OLED TV panels ($189M)"),
        ("87141090", "Motorcycle parts ($219M)"),
        ("87116020", "Electric scooters ($144M)"),
    ]
    sub = decomp.set_index("hs8").loc[[o[0] for o in order]].copy()
    sub["lbl"] = [o[1] for o in order]
    sub = sub.iloc[::-1].reset_index()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 6.3), sharey=True, gridspec_kw={"width_ratios": [1.18, 1.0]})
    y = np.arange(len(sub))

    # Panel A: Monthly-median Quantity YoY % (capped bar display for readability)
    qty_vals = sub["med_qty_h1_yoy_pct"].values
    uv_vals = sub["med_uv_h1_yoy_pct"].values
    qty_disp = np.clip(qty_vals, -100, 260)
    q_cols = [CORAL if (q > 25 and u < -15) else (TEAL if q < -15 else NAVY) for q, u in zip(qty_vals, uv_vals)]
    ax1.axvline(0, color="#475569", lw=1.0)
    ax1.barh(y, qty_disp, height=0.64, color=q_cols)
    for i, (hs_code, qv, qd) in enumerate(zip(sub["hs8"].values, qty_vals, qty_disp)):
        if hs_code == "87116020":
            lbl_q = "257x"
            ax1.text(qd + 6, i, lbl_q, va="center", ha="left", fontsize=9.3, fontweight="bold", color=q_cols[i])
        elif qv >= 0:
            ax1.text(qd + 6, i, f"{qv:+.0f}%", va="center", ha="left", fontsize=9.3, fontweight="bold", color=q_cols[i])
        else:
            ax1.text(qd - 6, i, f"{qv:+.0f}%", va="center", ha="right", fontsize=9.3, fontweight="bold", color=q_cols[i])

    ax1.set_yticks(y)
    ax1.set_yticklabels(sub["lbl"], fontsize=9.8, color=DARK_TEXT)
    ax1.set_xlim(-142, 335)
    ax1.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax1.tick_params(axis="x", labelsize=9.8)
    ax1.set_xlabel("Median Monthly Quantity Change, H1'27 vs H1'26 (%)", fontsize=10.0)
    ax1.set_title("A. Physical Volume Change (Bars capped at +260%)", loc="left", fontsize=10.8, pad=10)
    clean_axes(ax1, "x")

    # Panel B: Median Monthly Unit Value (Landed Price) YoY %
    uv_cols = [CORAL if u <= -15 else (AMBER if u >= 30 else NAVY) for u in uv_vals]
    ax2.axvline(0, color="#475569", lw=1.0)
    ax2.barh(y, uv_vals, height=0.64, color=uv_cols)
    for i, uv in enumerate(uv_vals):
        if uv >= 0:
            ax2.text(uv + 5, i, f"{uv:+.0f}%", va="center", ha="left", fontsize=9.3, fontweight="bold", color=uv_cols[i])
        else:
            ax2.text(uv - 5, i, f"{uv:+.0f}%", va="center", ha="right", fontsize=9.3, fontweight="bold", color=uv_cols[i])

    ax2.set_xlim(-98, 255)
    ax2.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax2.tick_params(axis="x", labelsize=9.8)
    ax2.set_xlabel("Median Monthly Price Change, H1'27 vs H1'26 (%)", fontsize=10.0)
    ax2.set_title("B. Landed Unit-Price Change (Median $/Unit)", loc="left", fontsize=10.8, pad=10)
    clean_axes(ax2, "x")

    # Legend above
    handles = [
        mpatches.Patch(color=CORAL, label="Volume surge + median price drop"),
        mpatches.Patch(color=AMBER, label="Price / mix jump (inflation or consignment mix)"),
        mpatches.Patch(color=TEAL, label="Volume contraction (policy / demand / mix)"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.53, 0.892), ncol=3, fontsize=8.8, columnspacing=1.1)

    fig.text(0.03, 0.972, "Volume vs. Price at HS8: Memory Chips Tripled in Price, Laptops Fell 32% in Units, E-Scooters & EVs Dropped", fontsize=12.2, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.925, "Monthly medians filter single-month DGCI&S quantity glitches (as seen in wafers, magnets, and embroidery machines).", fontsize=9.5, color="#475569", va="top")
    fig.text(0.03, 0.014, "Source: DGCI&S HS8 imports (China+HK, Apr–Sep 2026 vs Apr–Sep 2025, uniform units). *Phone parts UV jump reflects Ireland-to-China consignment shift.", fontsize=8.2, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.255, right=0.975, top=0.775, bottom=0.125, wspace=0.075)
    fig.savefig(FIG_DIR / "10_hs8_volume_vs_price_decomposition.png", dpi=350)
    plt.close(fig)


def fig11_trade_remedy_price_tests(mip: pd.DataFrame, steel: pd.DataFrame, petro: pd.DataFrame) -> None:
    """Three-panel empirical HS8 price test of India's 2025-26 trade remedies."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.4, 5.8), gridspec_kw={"width_ratios": [1.08, 1.15, 1.02]})

    # --- Panel A: Penicillin-G & 6-APA monthly $/kg vs DGFT MIP floors ---
    months_lbl = ["Apr\n25", "May\n25", "Jun\n25", "Jul\n25", "Aug\n25", "Sep\n25", "Apr\n26", "May\n26", "Jun\n26", "Jul\n26", "Aug\n26", "Sep\n26"]
    x = np.arange(12)
    peng = mip[mip["hs8"] == "29411010"].sort_values("month")["cnhk_uv_usd_kg"].values
    apa = mip[mip["hs8"] == "29411050"].sort_values("month")["cnhk_uv_usd_kg"].values

    ax1.axvline(5.5, color="#94A3B8", linestyle=":", lw=1.4)
    ax1.text(5.5, 43.2, "Jan 2026\nMIP", ha="center", va="top", fontsize=8.2, fontweight="bold", color=SLATE, bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none"))

    ax1.plot(x[:6], peng[:6], "o-", color=NAVY, lw=2.3, ms=5.0, label="Penicillin-G")
    ax1.plot(x[6:], peng[6:], "o-", color=NAVY, lw=2.3, ms=5.0)
    ax1.plot(x[:6], apa[:6], "s-", color=CORAL, lw=2.3, ms=5.0, label="6-APA")
    ax1.plot(x[6:], apa[6:], "s-", color=CORAL, lw=2.3, ms=5.0)

    ax1.axhline(23.6, color=NAVY, linestyle="--", lw=1.1, alpha=0.8)
    ax1.text(2.8, 24.4, "Pen-G MIP (~$23.6)", fontsize=7.8, color=NAVY, fontweight="bold", bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.9))
    ax1.axhline(36.2, color=CORAL, linestyle="--", lw=1.1, alpha=0.8)
    ax1.text(0.0, 37.0, "6-APA MIP (~$36.2)", fontsize=7.9, color=CORAL, fontweight="bold")

    ax1.annotate("$25.3\n(Sep 26)", xy=(11, peng[-1]), xytext=(8.2, 30.8), fontsize=8.3, fontweight="bold", color=NAVY,
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0))
    ax1.annotate("Below floor ($23/kg;\nexport-exempt?)", xy=(10, apa[-2]), xytext=(5.9, 11.0), fontsize=7.6, color=CORAL,
                 bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0))

    ax1.set_xticks(x)
    ax1.set_xticklabels(months_lbl, fontsize=7.6)
    ax1.tick_params(axis="y", labelsize=9.2)
    ax1.set_ylim(10, 44.8)
    ax1.set_ylabel("China+HK Landed CIF Price (USD / kg)", fontsize=9.8)
    ax1.set_title("A. Penicillin MIP: Vol. Fell, Pen-G Hit Floor", loc="left", fontsize=9.8, pad=22)
    ax1.legend(loc="upper left", bbox_to_anchor=(0.0, 1.085), ncol=2, fontsize=8.2, columnspacing=1.0)
    clean_axes(ax1, "y")

    # --- Panel B: Flat Steel Safeguard CIF floors vs China H1 FY27 $/MT ---
    picks_st = [
        ("72083690", "HR Coils >10mm\n($173M, +4250% qty)", 675),
        ("72083990", "HR Coils <3mm\n($20M, -30% qty)", 675),
        ("72091820", "CR Coils <0.5mm\n($19M, +55% qty)", 824),
        ("72107000", "Colour-Coated\n($12M, -71% qty)", 964),
        ("72085110", "HR Plates >10mm\n($75M, +128% qty)", 695),
        ("72254019", "Alloy HR Plates\n($53M, +1838% qty)", 695),
    ]
    st_idx = steel.set_index("hs8")
    s_labels = [p[1] for p in picks_st][::-1]
    s_uvs = [float(st_idx.loc[p[0], "h1_fy2026_27_usd_mt"]) for p in picks_st][::-1]
    s_fls = [p[2] for p in picks_st][::-1]
    ys = np.arange(len(s_labels))

    bar_cols = [TEAL if uv >= fl else CORAL for uv, fl in zip(s_uvs, s_fls)]
    ax2.barh(ys, s_uvs, height=0.58, color=bar_cols, alpha=0.9)
    for i, (uv, fl) in enumerate(zip(s_uvs, s_fls)):
        ax2.plot([fl, fl], [i - 0.37, i + 0.37], color=DARK_TEXT, lw=2.6)
        ax2.text(max(uv, fl) + 22, i, f"${uv:.0f} vs ${fl}", va="center", ha="left", fontsize=8.6, fontweight="bold", color=bar_cols[i])

    ax2.set_yticks(ys)
    ax2.set_yticklabels(s_labels, fontsize=8.6, color=DARK_TEXT)
    ax2.tick_params(axis="x", labelsize=9.0)
    ax2.set_xlim(0, 1450)
    ax2.set_xlabel("H1 FY27 Landed Price vs CBIC Floor (USD / MT)", fontsize=9.8)
    ax2.set_title("B. Flat Steel Safeguard CIF Floor Test", loc="left", fontsize=10.1, pad=22)
    h_st = [
        mpatches.Patch(color=CORAL, label="Below floor (11.5% SG)"),
        mpatches.Patch(color=TEAL, label="Above floor (exempt)"),
    ]
    ax2.legend(handles=h_st, loc="upper left", bbox_to_anchor=(-0.04, 1.085), ncol=2, fontsize=8.1, columnspacing=0.9)
    clean_axes(ax2, "x")

    # --- Panel C: Post-QCO Petrochemicals: China vs Benchmarks (H1 FY27 $/MT) ---
    prods = ["Styrene\n(29025000)", "PTA\n(29173600)", "Polypropylene\n(39021000)"]
    p_codes = ["29025000", "29173600", "39021000"]
    cn_p, kr_p, asean_p = [], [], []
    for code in p_codes:
        sub = petro[petro["hs8"] == code]
        cn_p.append(float(sub[sub["country_std"] == "China"]["h1_fy2026_27_usd_mt"].iloc[0]))
        kr_p.append(float(sub[sub["country_std"] == "South Korea"]["h1_fy2026_27_usd_mt"].iloc[0]))
        as_sub = sub[sub["partner_group"] == "ASEAN-5"]
        asean_p.append(float(as_sub["h1_fy2026_27_m"].sum() * 1e6 / (as_sub["h1_fy2026_27_mt"].sum() * 1000.0) * 1000.0))

    xp = np.arange(3)
    w = 0.27
    b1 = ax3.bar(xp - w, cn_p, width=w, color=CORAL, label="China")
    b2 = ax3.bar(xp, kr_p, width=w, color=NAVY, label="South Korea")
    b3 = ax3.bar(xp + w, asean_p, width=w, color=TEAL, label="ASEAN-5 avg")
    for idx_s, bars in enumerate([b1, b2, b3]):
        for b in bars:
            h = b.get_height()
            x_off = -0.04 if idx_s == 0 else (0.04 if idx_s == 2 else 0.0)
            ax3.text(
                b.get_x() + b.get_width() / 2 + x_off,
                h + 28,
                f"${h:,.0f}",
                ha="center",
                va="bottom",
                fontsize=7.6,
                fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.08", fc="white", ec="none", alpha=0.82),
            )

    ax3.set_xticks(xp)
    ax3.set_xticklabels(prods, fontsize=8.8, color=DARK_TEXT)
    ax3.tick_params(axis="y", labelsize=9.0)
    ax3.set_ylim(0, 1820)
    ax3.set_ylabel("H1 FY27 Landed Price (USD / MT)", fontsize=9.8)
    ax3.set_title("C. Post-QCO Petrochems (H1 FY27)", loc="left", fontsize=10.1, pad=22)
    ax3.legend(loc="upper left", bbox_to_anchor=(-0.03, 1.085), ncol=3, fontsize=7.9, columnspacing=0.7, handlelength=1.1)
    clean_axes(ax3, "y")

    fig.text(0.03, 0.968, "Forensic HS8 Policy Tests: Penicillin Volumes Fell, Steel Split Across CIF Floors, Petrochems Cleared at Market Price", fontsize=11.9, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.918, "Penicillin MIP lines shown at ~Rs 94/$ (H1 FY27); black ticks in Panel B mark CBIC safeguard floors; Panel C shows styrene & PTA at regional prices.", fontsize=9.2, color="#475569", va="top")
    fig.text(0.03, 0.014, "Source: DGCI&S HS8 imports (Value USD + Quantity, Apr–Sep 2025 & Apr–Sep 2026) joined to DGFT Notif. 56/2025-26 & CBIC 02/2025-Customs (SG).", fontsize=8.3, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.055, right=0.98, top=0.77, bottom=0.145, wspace=0.42)
    fig.savefig(FIG_DIR / "11_hs8_trade_remedy_price_tests.png", dpi=350)
    plt.close(fig)


def fig12_solar_arbitrage(sol: pd.DataFrame, m: pd.DataFrame) -> None:
    """Three-panel Solar HS8 forensics: Glass ($/SQM), Frames ($/MT tariff arbitrage), Silicon Wafers price crash."""
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.4, 5.7), gridspec_kw={"width_ratios": [1.0, 1.05, 1.05]})

    # Panel A: Tempered Solar Glass (70071900) H1 FY27 $/SQM by country
    gl = sol[sol["hs8"] == "70071900"].set_index("country_std")
    c_gl = ["China", "Malaysia", "Indonesia", "Vietnam"]
    v_gl = [float(gl.loc[c, "h1_27_uv"]) for c in c_gl]
    m_gl = [float(gl.loc[c, "h1_27_m"]) for c in c_gl]
    cols_gl = [NAVY, TEAL, TEAL, AMBER]
    bars = ax1.bar(np.arange(len(c_gl)), v_gl, width=0.56, color=cols_gl)
    for b, val, dm in zip(bars, v_gl, m_gl):
        ax1.text(b.get_x() + b.get_width() / 2, val + 0.09, f"${val:.2f}\n(${dm:.0f}M)", ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax1.set_xticks(np.arange(len(c_gl)))
    ax1.set_xticklabels(["China\n(ADD)", "Malaysia\n(No ADD)", "Indonesia\n(No ADD)", "Vietnam\n(ADD)"], fontsize=8.9, color=DARK_TEXT)
    ax1.tick_params(axis="y", labelsize=9.2)
    ax1.set_ylim(0, 3.7)
    ax1.set_ylabel("H1 FY27 Landed Price (USD / SQM)", fontsize=9.8)
    ax1.set_title("A. Solar Glass: ASEAN Matches China", loc="left", fontsize=9.8, pad=22)
    clean_axes(ax1, "y")

    # Panel B: Solar Alu Frames (76109030) — Exact $577/MT Tariff-Arbitrage Wedge!
    fr = sol[sol["hs8"] == "76109030"].set_index("country_std")
    cn_f = float(fr.loc["China", "h1_27_uv"])
    my_f = float(fr.loc["Malaysia", "h1_27_uv"])
    vn_f = float(fr.loc["Vietnam", "h1_27_uv"])
    x2 = np.arange(3)
    ax2.bar([0], [cn_f], width=0.52, color=NAVY, label="China CIF")
    ax2.bar([0], [577], bottom=[cn_f], width=0.52, color=CORAL, alpha=0.84, hatch="//", edgecolor="white", label="India ADD ($577)")
    ax2.bar([1, 2], [my_f, vn_f], width=0.52, color=TEAL, label="ASEAN CIF")
    ax2.axhline(cn_f + 577, color=CORAL, linestyle="--", lw=1.2, alpha=0.85)

    ax2.text(0, cn_f / 2, f"CIF\n${cn_f:,.0f}", ha="center", va="center", color="white", fontsize=9.0, fontweight="bold")
    ax2.text(0, cn_f + 577 + 120, f"Landed: ${cn_f+577:,.0f}", ha="center", va="bottom", color=CORAL, fontsize=8.8, fontweight="bold")
    ax2.text(1, my_f + 120, f"${my_f:,.0f}\n(${fr.loc['Malaysia','h1_27_m']:.0f}M)", ha="center", va="bottom", color=TEAL, fontsize=8.8, fontweight="bold")
    ax2.text(2, vn_f + 120, f"${vn_f:,.0f}\n(${fr.loc['Vietnam','h1_27_m']:.0f}M)", ha="center", va="bottom", color=TEAL, fontsize=8.8, fontweight="bold")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(["China +\n$577 ADD", "Malaysia\n(No ADD)", "Vietnam\n(No ADD)"], fontsize=9.0, color=DARK_TEXT)
    ax2.tick_params(axis="y", labelsize=9.2)
    ax2.set_ylim(0, 5500)
    ax2.set_ylabel("H1 FY27 Price (USD / MT)", fontsize=9.8)
    ax2.set_title("B. Solar Frames: $577/MT Arbitrage", loc="left", fontsize=9.8, pad=22)
    ax2.legend(loc="upper left", bbox_to_anchor=(-0.05, 1.085), ncol=3, fontsize=7.8, columnspacing=0.65, handlelength=1.1)
    clean_axes(ax2, "y")

    # Panel C: Silicon Wafers (38180010) — Next upstream bottleneck (98.3% China share)
    # Use clean dollar values ($M) for bars and monthly median $/kg in H1 FY26/H1 FY27 to filter June 2026 qty glitch
    wf = m[(m["hs8"] == "38180010") & (m["is_china_hk"])]
    periods = ["FY22-23", "FY23-24", "FY24-25", "FY25-26", "H1 FY26", "H1 FY27"]
    tags = ["fy2022_23", "fy2023_24", "fy2024_25", "fy2025_26", "h1_fy2025_26", "h1_fy2026_27"]
    w_val_m = [float(wf[f"{t}_usd"].sum() / 1e6) for t in tags]
    m25 = ["2025_04", "2025_05", "2025_06", "2025_07", "2025_08", "2025_09"]
    m26 = ["2026_04", "2026_05", "2026_06", "2026_07", "2026_08", "2026_09"]
    med_h1_26 = float(np.median([wf[f"m_{mo}_usd"].sum() / wf[f"m_{mo}_qty"].sum() for mo in m25]))
    med_h1_27 = float(np.median([wf[f"m_{mo}_usd"].sum() / wf[f"m_{mo}_qty"].sum() for mo in m26]))
    w_uv = [
        float(wf["fy2022_23_usd"].sum() / wf["fy2022_23_qty"].sum()),
        float(wf["fy2023_24_usd"].sum() / wf["fy2023_24_qty"].sum()),
        float(wf["fy2024_25_usd"].sum() / wf["fy2024_25_qty"].sum()),
        float(wf["fy2025_26_usd"].sum() / wf["fy2025_26_qty"].sum()),
        med_h1_26,
        med_h1_27,
    ]

    x3 = np.arange(len(periods))
    ax3.bar(x3, w_val_m, width=0.52, color="#93C5FD", label="Imports ($M)")
    ax3_r = ax3.twinx()
    ax3_r.plot(x3, w_uv, "o-", color=CORAL, lw=2.6, ms=6.2, label="Price ($/kg)", zorder=4)
    for i, (valm, u) in enumerate(zip(w_val_m, w_uv)):
        y_off = 2.6 if i in (0, 1) else 2.8
        ax3_r.text(
            i,
            u + y_off,
            f"${u:.1f}",
            ha="center",
            va="bottom",
            fontsize=8.6,
            fontweight="bold",
            color=CORAL,
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.88),
            zorder=5,
        )

    ax3.set_xticks(x3)
    ax3.set_xticklabels(["FY23", "FY24", "FY25", "FY26", "H1'26", "H1'27"], fontsize=8.9, color=DARK_TEXT)
    ax3.tick_params(axis="y", labelsize=9.2)
    ax3_r.tick_params(axis="y", labelsize=9.2)
    ax3.set_ylabel("Imports from China+HK (USD Millions)", color=NAVY, fontsize=9.6)
    ax3_r.set_ylabel("Landed Price (USD / kg)", color=CORAL, fontsize=9.8)
    ax3.set_ylim(0, 480)
    ax3_r.set_ylim(0, 59)
    ax3.spines["top"].set_visible(False)
    ax3_r.spines["top"].set_visible(False)
    ax3.grid(axis="y", linestyle="--", lw=0.6, color=GRID_COL, alpha=0.8)
    ax3.set_title("C. Silicon Wafers: -56% vs FY24", loc="left", fontsize=9.8, pad=22)
    h1, l1 = ax3.get_legend_handles_labels()
    h2, l2 = ax3_r.get_legend_handles_labels()
    ax3.legend(h1 + h2, l1 + l2, loc="upper left", bbox_to_anchor=(0.0, 1.085), ncol=2, fontsize=8.1)

    fig.text(0.03, 0.968, "Solar Supply-Chain Forensics: ASEAN Priced Inside India's ADD Wedge as Upstream Wafer Imports Surged", fontsize=12.1, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.918, "Malaysia's aluminium frame CIF ($4,307/MT) matches China CIF + $577 ADD ($4,298/MT); wafer prices fell $29.5 → $12.8/kg (median) since FY24.", fontsize=9.1, color="#475569", va="top")
    fig.text(0.03, 0.014, "Source: DGCI&S HS8 imports (FY23–H1 FY27). Panel C uses monthly median $/kg in H1 FY26–27 to filter a June 2026 quantity anomaly; ADD: CBIC 16/2024 & 11/2025.", fontsize=8.0, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.055, right=0.94, top=0.77, bottom=0.145, wspace=0.35)
    fig.savefig(FIG_DIR / "12_hs8_solar_arbitrage_prices.png", dpi=350)
    plt.close(fig)


def main() -> None:
    setup_style()
    decomp = pd.read_csv(AN_DIR / "hs8_electronics_and_liion_decomposition.csv", dtype={"hs8": str})
    mip = pd.read_csv(AN_DIR / "hs8_penicillin_mip_monthly.csv", dtype={"hs8": str})
    steel = pd.read_csv(AN_DIR / "hs8_steel_safeguard_prices.csv", dtype={"hs8": str})
    petro = pd.read_csv(AN_DIR / "hs8_petrochem_post_qco_benchmarks.csv", dtype={"hs8": str})
    sol = pd.read_csv(AN_DIR / "hs8_solar_rerouting_prices.csv", dtype={"hs8": str})
    m = pd.read_parquet(PROC_DIR / "dgcis_imports_hs8_selected_master.parquet")

    fig10_volume_vs_price(decomp)
    fig11_trade_remedy_price_tests(mip, steel, petro)
    fig12_solar_arbitrage(sol, m)

    for p in sorted(FIG_DIR.glob("1[0-2]_*.png")):
        print(f"  {p.relative_to(REPO_ROOT)} ({p.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
