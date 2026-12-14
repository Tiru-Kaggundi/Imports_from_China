"""Generate publication-grade 300-dpi Stage 1 figures for the Substack refresh (`figures/`).

Consistent Indian Westerlies visual system:
- Palette: Deep Navy (#1F4E79), Forest Teal (#2E8B57), Brick Coral (#C0392B),
  Warm Amber (#D97706), Slate Gray (#64748B)
- Typography: DejaVu Sans, crisp hierarchy (title, analytical subtitle, source footer)
- Clean axes: top/right spines removed, subtle horizontal/vertical gridlines, direct labels
- `text.parse_math = False` so literal `$` signs never trigger matplotlib math mode.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
PROC_DIR = REPO_ROOT / "data" / "processed"
AN_DIR = PROC_DIR / "analysis"
REF_DIR = REPO_ROOT / "data" / "reference"
FIG_DIR = REPO_ROOT / "figures"

NAVY = "#1F4E79"
TEAL = "#2E8B57"
CORAL = "#C0392B"
AMBER = "#D97706"
SLATE = "#64748B"
GRID_COL = "#CBD5E1"
DARK_TEXT = "#0F172A"

BEC_COLORS = {"INT": NAVY, "CAP": TEAL, "CONS": CORAL}


def setup_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
            "text.parse_math": False,
            "axes.edgecolor": "#94A3B8",
            "axes.linewidth": 0.8,
            "axes.titlesize": 12.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.5,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "legend.frameon": False,
            "legend.fontsize": 9.2,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "text.color": DARK_TEXT,
            "axes.labelcolor": DARK_TEXT,
            "xtick.color": "#334155",
            "ytick.color": "#334155",
        }
    )


def clean_axes(ax: plt.Axes, grid_axis: str = "y") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=grid_axis, linestyle="--", linewidth=0.6, color=GRID_COL, alpha=0.8)
    ax.set_axisbelow(True)


def add_header_footer(fig: plt.Figure, title: str, subtitle: str, source: str, title_size: float = 13.8) -> None:
    fig.text(0.04, 0.968, title, fontsize=title_size, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.04, 0.922, subtitle, fontsize=10.0, color="#475569", va="top")
    fig.text(0.04, 0.015, source, fontsize=8.3, color=SLATE, va="bottom")


def fig01_headline_trade_balance(tb: pd.DataFrame) -> None:
    cnhk = tb[tb["partner"] == "China+HK"].reset_index(drop=True)
    cn = tb[tb["partner"] == "China_only"].reset_index(drop=True)
    labels = ["FY22-23", "FY23-24", "FY24-25", "FY25-26", "H1 FY26\n(Apr-Sep 25)", "H1 FY27\n(Apr-Sep 26)"]
    x = np.arange(len(labels))
    w = 0.27

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.8), gridspec_kw={"width_ratios": [1.35, 1.0]})

    imp = cnhk["imports_usd_m"] / 1000
    exp = cnhk["exports_usd_m"] / 1000
    deficit = (-cnhk["trade_balance_usd_m"]) / 1000

    b1 = ax1.bar(x - w, imp, width=w, color=NAVY, label="Imports from China+HK")
    b2 = ax1.bar(x, exp, width=w, color=TEAL, label="Exports to China+HK")
    b3 = ax1.bar(x + w, deficit, width=w, color=CORAL, label="Trade Deficit (magnitude)")

    ax1.axvline(3.5, color="#94A3B8", linestyle=":", linewidth=1.2)
    ax1.text(1.5, 169, "Full Financial Years (Apr–Mar)", ha="center", fontsize=8.8, color=SLATE, fontweight="bold")
    ax1.text(4.5, 169, "6-Month Momentum", ha="center", fontsize=8.8, color=SLATE, fontweight="bold")

    for bars, col in [(b1, NAVY), (b2, TEAL), (b3, CORAL)]:
        for bar in bars:
            h = bar.get_height()
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                h + 2.2,
                f"{h:.1f}",
                ha="center",
                va="bottom",
                fontsize=7.8,
                fontweight="bold",
                color=col,
            )

    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.8)
    ax1.set_ylabel("USD Billion")
    ax1.set_ylim(0, 180)
    ax1.set_title("A. Bilateral Goods Trade & Deficit (China + Hong Kong)", loc="left", fontsize=11, pad=10)
    ax1.legend(loc="upper left", bbox_to_anchor=(0.0, 0.93), ncol=1, fontsize=8.8)
    clean_axes(ax1, "y")

    imp_sh = cnhk["share_of_india_imports_pct"]
    def_sh = cnhk["share_of_india_deficit_pct"]
    cn_imp_sh = cn["share_of_india_imports_pct"]

    ax2.plot(x[:4], def_sh[:4], marker="o", lw=2.5, color=CORAL, label="China+HK Share of India's Deficit")
    ax2.plot(x[4:], def_sh[4:], marker="o", lw=2.5, linestyle="--", color=CORAL)
    ax2.plot(x[:4], imp_sh[:4], marker="s", lw=2.5, color=NAVY, label="China+HK Share of India's Imports")
    ax2.plot(x[4:], imp_sh[4:], marker="s", lw=2.5, linestyle="--", color=NAVY)
    ax2.plot(x[:4], cn_imp_sh[:4], marker="^", lw=1.8, color="#60A5FA", label="China-only Share of India's Imports")
    ax2.plot(x[4:], cn_imp_sh[4:], marker="^", lw=1.8, linestyle="--", color="#60A5FA")

    ax2.axvline(3.5, color="#94A3B8", linestyle=":", linewidth=1.2)
    for i in range(len(x)):
        ax2.annotate(f"{def_sh.iloc[i]:.1f}%", (x[i], def_sh.iloc[i]), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.2, fontweight="bold", color=CORAL)
        ax2.annotate(f"{imp_sh.iloc[i]:.1f}%", (x[i], imp_sh.iloc[i]), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=8.2, fontweight="bold", color=NAVY)
        ax2.annotate(f"{cn_imp_sh.iloc[i]:.1f}%", (x[i], cn_imp_sh.iloc[i]), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=7.8, color="#2563EB")

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.5)
    ax2.set_ylabel("Share of India's World Total (%)")
    ax2.set_ylim(8, 50)
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax2.set_title("B. China+HK Share of India's Imports & Trade Deficit", loc="left", fontsize=11, pad=10)
    ax2.legend(loc="lower right", fontsize=8.3)
    clean_axes(ax2, "y")

    add_header_footer(
        fig,
        "India's Trade Deficit with China + Hong Kong Hit $128.4B in FY26 — and 42.8% of Total Deficit in H1 FY27",
        "Even with exports jumping +35.9% YoY in H1 FY27, China+HK imports surged +24.4% to $92.8B (21.2% of India's total imports).",
        "Source: DGCI&S (Country of Consignment / Destination, exact USD). China+HK combines CHINA P RP and HONG KONG.",
    )
    fig.subplots_adjust(left=0.06, right=0.98, top=0.82, bottom=0.14, wspace=0.22)
    fig.savefig(FIG_DIR / "01_headline_trade_balance_fy23_h1fy27.png", dpi=300)
    plt.close(fig)


def fig02_bec_stacked_bar(bec: pd.DataFrame) -> None:
    sub = bec[(bec["scope"] == "China+HK") & (bec["level"] == "folded_3class")].set_index("bec5_class")
    periods = ["fy23", "fy24", "fy25", "fy26", "h1_fy26", "h1_fy27"]
    labels = ["FY22-23", "FY23-24", "FY24-25", "FY25-26", "H1 FY26\n(Apr-Sep 25)", "H1 FY27\n(Apr-Sep 26)"]
    x = np.arange(len(labels))

    int_v = np.array([sub.loc["INT", f"{p}_usd_m"] / 1000 for p in periods])
    cap_v = np.array([sub.loc["CAP", f"{p}_usd_m"] / 1000 for p in periods])
    cons_v = np.array([sub.loc["CONS", f"{p}_usd_m"] / 1000 for p in periods])
    totals = int_v + cap_v + cons_v

    fig, ax = plt.subplots(figsize=(11.6, 6.4))
    w = 0.56
    ax.bar(x, int_v, width=w, color=NAVY, label="Intermediate Goods (incl. INT hybrids)")
    ax.bar(x, cap_v, width=w, bottom=int_v, color=TEAL, label="Capital Goods (incl. CAP hybrids)")
    ax.bar(x, cons_v, width=w, bottom=int_v + cap_v, color=CORAL, label="Consumer Goods (incl. CONS hybrids & smartphones)")

    ax.axvline(3.5, color="#94A3B8", linestyle="--", linewidth=1.3)
    ax.text(1.5, 174, "Full Financial Years (Apr–Mar)", ha="center", fontsize=9.4, color=SLATE, fontweight="bold")
    ax.text(4.5, 174, "Half-Year Momentum", ha="center", fontsize=9.4, color=SLATE, fontweight="bold")

    for i in range(len(x)):
        ax.text(x[i], int_v[i] / 2, f"${int_v[i]:.1f}B\n({int_v[i]/totals[i]*100:.1f}%)", ha="center", va="center", color="white", fontsize=9.2, fontweight="bold")
        ax.text(x[i], int_v[i] + cap_v[i] / 2, f"${cap_v[i]:.1f}B\n({cap_v[i]/totals[i]*100:.1f}%)", ha="center", va="center", color="white", fontsize=8.8, fontweight="bold")
        cons_pct = cons_v[i] / totals[i] * 100
        ax.text(x[i], int_v[i] + cap_v[i] + cons_v[i] / 2, f"${cons_v[i]:.1f}B ({cons_pct:.1f}%)", ha="center", va="center", color="white", fontsize=7.8, fontweight="bold")
        ax.text(x[i], totals[i] + 3.0, f"${totals[i]:.1f}B", ha="center", va="bottom", color=DARK_TEXT, fontsize=10.5, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.8)
    ax.set_ylabel("USD Billion")
    ax.set_ylim(0, 186)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.09), ncol=3, fontsize=8.9)
    clean_axes(ax, "y")

    add_header_footer(
        fig,
        "Not Consumer Dumping: Intermediates Climbed to 74.3% in FY26 and 76.6% in H1 FY27",
        "Consumer goods fell below 5% of China+HK imports in H1 FY27 ($4.4B); excluding HK bullion/diamonds (Ch. 71), INT is still 76.0%.",
        "Source: DGCI&S HS6 imports mapped to UN BEC Rev. 5 (HS2022 concordance; first-listed use folds hybrids as in 2024 post; 851713 smartphones = CONS).",
    )
    fig.subplots_adjust(left=0.07, right=0.97, top=0.80, bottom=0.14)
    fig.savefig(FIG_DIR / "02_bec_stacked_bar_fy23_h1fy27.png", dpi=300)
    plt.close(fig)


def fig03_dependence_bubble(hs: pd.DataFrame) -> None:
    df = hs[hs["cnhk_fy26_m"] >= 30.0].copy()
    fig, ax = plt.subplots(figsize=(10.8, 6.9))

    ax.axvspan(80, 106, color="#FEE2E2", alpha=0.45, zorder=0)
    ax.axvspan(50, 80, color="#FEF3C7", alpha=0.25, zorder=0)
    ax.axvline(80, color=CORAL, linestyle="--", linewidth=1.4, zorder=1)
    ax.axvline(50, color=AMBER, linestyle="--", linewidth=1.2, zorder=1)

    for cls, label in [("INT", "Intermediate (folded)"), ("CAP", "Capital (folded)"), ("CONS", "Consumer (folded)")]:
        sub = df[df["bec5_end_use_folded"] == cls]
        sizes = np.clip(sub["cnhk_fy26_m"] * 0.11, 15, 1100)
        ax.scatter(
            sub["cnhk_share_fy26_pct"],
            sub["cnhk_fy26_m"],
            s=sizes,
            color=BEC_COLORS[cls],
            alpha=0.76,
            edgecolors="white",
            linewidths=0.7,
            label=label,
            zorder=3,
        )

    ax.set_yscale("log")
    ax.set_xlim(-2, 106)
    ax.set_ylim(25, 52000)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"${int(v):,}M" if v < 1000 else f"${v/1000:.0f}B"))
    ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax.set_xlabel("China + Hong Kong Share of India's World Imports (FY2025-26, %)", fontsize=10.8, fontweight="medium")
    ax.set_ylabel("FY2025-26 Imports from China + Hong Kong (Log Scale)", fontsize=10.8, fontweight="medium")
    ax.tick_params(axis="both", labelsize=10.0)

    # Zone headers cleanly centered in open top headroom, well clear of 50%/80% lines
    ax.text(93.0, 45000, "Extreme Dependence (≥80%)\n722 HS6 lines ($25.7B)", ha="center", va="top", fontsize=8.8, fontweight="bold", color=CORAL)
    ax.text(65.0, 45000, "Majority Dependence (50–80%)\n949 HS6 lines ($69.5B)", ha="center", va="top", fontsize=8.8, fontweight="bold", color="#B45309")

    # Dynamically pull values & shares from df — never hardcode numbers!
    # Exact data-coordinate box centers (tx, ty) carefully positioned in open whitespace with zero bubble/box overlap.
    # Format: hs6 -> (short_title, extra_suffix, tx, ty, ha)
    specs = {
        "851779": ("Phone/telecom parts", " → 89% H1'27", 60.5, 22500, "center"),
        "854231": ("Processors/ICs", "", 37.0, 18500, "center"),
        "847130": ("Laptops", "", 85.2, 16500, "center"),
        "850760": ("Li-ion batteries", "", 95.5, 10800, "center"),
        "854232": ("Memory ICs", "", 55.2, 9600, "center"),
        "854239": ("Other ICs", "", 64.2, 6200, "center"),
        "710692": ("Silver (HK)", "", 22.8, 8800, "center"),
        "710812": ("Gold (HK)", "", 10.8, 6200, "center"),
        "710239": ("Diamonds (HK)", "", 27.0, 2150, "center"),
        "854142": ("Solar PV cells", " → 20% H1'27", 45.8, 1520, "center"),
        "852491": ("LCD displays", "", 97.6, 3150, "center"),
        "852412": ("OLED displays", "", 73.2, 2450, "center"),
        "850300": ("Motor/gen parts", "", 85.2, 2450, "center"),
        "310210": ("Urea", "", 10.8, 1620, "center"),
        "851713": ("Smartphones", "", 97.2, 1180, "center"),
    }
    hs_idx = df.set_index("hs6")
    for code, (name, suffix, tx, ty, ha) in specs.items():
        if code not in hs_idx.index:
            continue
        r = hs_idx.loc[code]
        val_b = r["cnhk_fy26_m"] / 1000.0
        sh = r["cnhk_share_fy26_pct"]
        bub_size = float(np.clip(r["cnhk_fy26_m"] * 0.11, 15, 1100))
        shrink_pt = float(np.sqrt(bub_size / np.pi) + 2.0)
        txt = f"{name}\n${val_b:.1f}B ({sh:.0f}%{suffix})"
        ax.annotate(
            txt,
            xy=(sh, r["cnhk_fy26_m"]),
            xytext=(tx, ty),
            textcoords="data",
            ha=ha,
            va="center",
            fontsize=7.3,
            fontweight="bold" if r["cnhk_fy26_m"] >= 3500 else "medium",
            color=DARK_TEXT,
            bbox=dict(boxstyle="round,pad=0.20", fc="white", ec="#94A3B8", lw=0.65, alpha=0.96),
            arrowprops=dict(arrowstyle="-", color="#64748B", lw=0.8, shrinkB=shrink_pt),
            zorder=5,
        )

    handles = [
        mpatches.Patch(color=NAVY, label="Intermediate (folded)"),
        mpatches.Patch(color=TEAL, label="Capital (folded)"),
        mpatches.Patch(color=CORAL, label="Consumer (folded)"),
    ]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.01, 0.02), fontsize=9.4, frameon=True, facecolor="white", edgecolor="#CBD5E1")
    clean_axes(ax, "y")

    fig.text(0.03, 0.968, "The Concentration Map: Where India's Supply Chain Depends Most Heavily on China + Hong Kong", fontsize=12.4, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.922, "Each bubble is one HS6 product with ≥$30M China+HK imports in FY2025-26 (644 products shown; 61.1% of China+HK value sits at ≥50% share).", fontsize=9.2, color="#475569", va="top")
    fig.text(0.03, 0.015, "Source: DGCI&S FY2025-26 HS6 imports across all 236 countries; UN BEC Rev. 5 folded end-use classification.", fontsize=8.6, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.08, right=0.98, top=0.86, bottom=0.115)
    fig.savefig(FIG_DIR / "03_dependence_bubble_fy26.png", dpi=600)
    plt.close(fig)


def fig04_dependence_shift(hs: pd.DataFrame) -> None:
    codes = [
        ("851779", "Phone & telecom parts ($11.8B FY26)"),
        ("290250", "Styrene monomer ($0.50B H1'27)"),
        ("854239", "Other integrated circuits ($3.4B)"),
        ("850760", "Lithium-ion batteries ($4.3B)"),
        ("852491", "LCD flat panel displays ($1.8B)"),
        ("854231", "Processors & controllers ($6.8B)"),
        ("854232", "Memory ICs ($3.6B; $5.3B H1'27)"),
        ("294110", "Penicillins & 6-APA ($0.47B; MIP)"),
        ("847130", "Laptops / portable PCs ($5.2B; IMS)"),
        ("761090", "Aluminium solar frames ($0.52B; ADD)"),
        ("700719", "Tempered solar glass ($0.99B; ADD)"),
        ("854142", "Solar PV cells ($1.9B; ALMM List-II)"),
    ]
    sub = hs.set_index("hs6").loc[[c[0] for c in codes]].copy()
    sub["label"] = [c[1] for c in codes]
    sub["delta"] = sub["cnhk_share_h1_fy27_pct"] - sub["cnhk_share_fy24_pct"]
    sub = sub.sort_values("delta", ascending=True)

    fig, ax = plt.subplots(figsize=(10.2, 6.2))
    y = np.arange(len(sub))

    ax.axvline(50, color=AMBER, linestyle=":", linewidth=1.3, alpha=0.85)
    ax.axvline(80, color=CORAL, linestyle=":", linewidth=1.3, alpha=0.85)

    for i, (_, r) in enumerate(sub.iterrows()):
        s24 = r["cnhk_share_fy24_pct"]
        s27 = r["cnhk_share_h1_fy27_pct"]
        col = CORAL if s27 > s24 else TEAL
        ax.annotate(
            "",
            xy=(s27, i),
            xytext=(s24, i),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=2.9, mutation_scale=15),
        )
        ax.scatter([s24], [i], color="white", edgecolors="#475569", s=74, linewidths=1.8, zorder=4)
        ax.scatter([s27], [i], color=col, s=80, zorder=5)

        diff = s27 - s24
        txt_x = max(s24, s27) + 2.2
        ax.text(txt_x, i, f"{s24:.0f}% → {s27:.0f}% ({diff:+.0f} pp)", va="center", ha="left", fontsize=9.6, fontweight="bold", color=col)

    ax.set_yticks(y)
    ax.set_yticklabels(sub["label"], fontsize=10.2, color=DARK_TEXT)
    ax.set_xlim(-2, 122)
    ax.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax.tick_params(axis="x", labelsize=10.0)
    ax.set_xlabel("China + Hong Kong Share of India's World Imports (%)", fontsize=10.8, fontweight="medium")
    clean_axes(ax, "x")

    ax.scatter([], [], color="white", edgecolors="#475569", s=74, linewidths=1.8, label="FY2023-24 share")
    ax.scatter([], [], color=CORAL, s=80, label="H1 FY27 (increased dependence)")
    ax.scatter([], [], color=TEAL, s=80, label="H1 FY27 (reduced dependence)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.47, 1.095), ncol=3, fontsize=9.4, columnspacing=1.1, handletextpad=0.4)

    fig.text(0.03, 0.968, "Diverging Dependence: Policy Cut Solar, Laptops & Penicillin — While Electronics & Styrene Surged", fontsize=12.0, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.920, "Change in China+HK share of India's world imports from FY2023-24 (hollow dot) to H1 FY27 Apr–Sep 2026 (filled arrow).", fontsize=9.8, color="#475569", va="top")
    fig.text(0.03, 0.015, "Source: DGCI&S HS6 imports (FY2023-24 vs Apr–Sep 2026). Labels note active trade/industrial policy measures.", fontsize=8.6, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.335, right=0.98, top=0.80, bottom=0.125)
    fig.savefig(FIG_DIR / "04_dependence_shift_fy24_to_h1fy27.png", dpi=350)
    plt.close(fig)


def fig05_sector_spotlights(sec: pd.DataFrame) -> None:
    keep = sec[~sec["spotlight_sector"].isin(["All other sectors", "Pharmaceuticals (Ch 30)"])].copy()
    keep = keep.sort_values("cnhk_fy26_m", ascending=True).reset_index(drop=True)

    short_names = {
        "Electronics & ICT supply chain": "Electronics & ICT supply chain",
        "Industrial machinery (Ch 84 ex-8471/73)": "Industrial machinery (Ch 84 ex-IT)",
        "Other chemicals & plastics (Ch 28/29/38/39)": "Chemicals & plastics (Ch 28/29/38/39)",
        "Precious metals & gems (Ch 71 - HK bullion/diamonds)": "Bullion & diamonds (Ch 71, mostly HK)",
        "Other electrical equipment (Ch 85)": "Other electrical equipment (Ch 85)",
        "Iron, steel & aluminium (Ch 72/73/76)": "Iron, steel & aluminium (Ch 72/73/76)",
        "Pharma APIs & organic intermediates": "Pharma APIs & intermediates",
        "Lithium-ion & accumulators (8507)": "Lithium-ion batteries (HS 8507)",
        "Solar cells & modules (854142/43)": "Solar cells & modules (854142/43)",
        "Fertilisers (Ch 31)": "Fertilisers (Ch 31)",
    }
    keep["short"] = keep["spotlight_sector"].map(short_names)
    y = np.arange(len(keep))
    h = 0.37

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 6.1), sharey=True, gridspec_kw={"width_ratios": [1.35, 1.0]})

    ax1.barh(y - h / 2, keep["cnhk_fy24_m"] / 1000, height=h, color="#93C5FD", label="FY2023-24")
    ax1.barh(y + h / 2, keep["cnhk_fy26_m"] / 1000, height=h, color=NAVY, label="FY2025-26")

    for i, r in keep.iterrows():
        v26 = r["cnhk_fy26_m"] / 1000
        yoy_h1 = r["cnhk_h1_yoy_pct"]
        tag_col = CORAL if yoy_h1 >= 25 else (TEAL if yoy_h1 <= -10 else SLATE)
        yoy_str = f"{yoy_h1:+.1f}%" if abs(yoy_h1) < 1.0 else f"{yoy_h1:+.0f}%"
        ax1.text(v26 + 0.9, i + h / 2, f"${v26:.1f}B  (H1'27: {yoy_str})", va="center", ha="left", fontsize=9.0, fontweight="bold", color=tag_col)

    ax1.set_yticks(y)
    ax1.set_yticklabels(keep["short"], fontsize=10.0, color=DARK_TEXT)
    ax1.set_xlabel("China + Hong Kong Imports (USD Billion)", fontsize=10.5)
    ax1.tick_params(axis="x", labelsize=9.8)
    ax1.set_xlim(0, 74)
    ax1.set_title("A. Value (FY24 vs FY26) & H1 FY27 Momentum", loc="left", fontsize=10.8, pad=10)
    ax1.legend(loc="lower right", fontsize=9.4)
    clean_axes(ax1, "x")

    ax2.axvline(50, color=AMBER, linestyle="--", lw=1.2, alpha=0.85)
    ax2.axvline(80, color=CORAL, linestyle="--", lw=1.2, alpha=0.85)
    ax2.barh(y - h / 2, keep["cnhk_share_fy26_pct"], height=h, color="#CBD5E1", label="FY2025-26 Share")
    ax2.barh(y + h / 2, keep["cnhk_share_h1_fy27_pct"], height=h, color=AMBER, label="H1 FY27 Share")
    for i, r in keep.iterrows():
        ax2.text(r["cnhk_share_h1_fy27_pct"] + 1.8, i + h / 2, f"{r['cnhk_share_h1_fy27_pct']:.1f}%", va="center", ha="left", fontsize=9.1, fontweight="bold", color=DARK_TEXT)

    ax2.set_xlabel("China + HK Share of India's World Imports (%)", fontsize=10.5)
    ax2.tick_params(axis="x", labelsize=9.8)
    ax2.set_xlim(0, 105)
    ax2.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax2.set_title("B. Market Share (FY26 vs H1 FY27)", loc="left", fontsize=10.8, pad=10)
    ax2.legend(loc="lower right", fontsize=9.4)
    clean_axes(ax2, "x")

    fig.text(0.03, 0.968, "Sector Scorecard: Electronics ($48.9B) & Lithium-Ion (86% Share) Power Growth as Solar Contracts", fontsize=13.2, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.920, "Hong Kong accounts for $10.0B of the $10.5B Chapter 71 bullion/diamonds bar (FY26), which cooled -22% in H1 FY27.", fontsize=9.8, color="#475569", va="top")
    fig.text(0.03, 0.015, "Source: DGCI&S HS6 imports (FY2023-24, FY2025-26, and Apr–Sep 2026 vs Apr–Sep 2025).", fontsize=8.6, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.28, right=0.98, top=0.83, bottom=0.125, wspace=0.09)
    fig.savefig(FIG_DIR / "05_sector_spotlights_fy24_fy26_h1fy27.png", dpi=350)
    plt.close(fig)


def fig06_top_surges_h1(surges: pd.DataFrame) -> None:
    sub = surges[surges["window"] == "H1_FY27_vs_H1_FY26_top_dollar_jump"].head(12).copy()
    short_labels = {
        "854232": "854232 · Memory ICs",
        "851779": "851779 · Phone & telecom parts",
        "850760": "850760 · Lithium-ion batteries",
        "854231": "854231 · Processors & controllers",
        "290250": "290250 · Styrene (post-QCO withdrawal)",
        "850300": "850300 · Electric motor/gen parts",
        "850440": "850440 · Static converters / inverters",
        "291736": "291736 · PTA (post-QCO withdrawal)",
        "853400": "853400 · Printed circuit boards",
        "847330": "847330 · Computer parts & accessories",
        "310221": "310221 · Ammonium sulphate fertiliser",
        "852492": "852492 · OLED flat panel displays",
    }
    sub["label"] = sub.apply(lambda r: short_labels.get(r["hs6"], f"{r['hs6']} · {str(r['hs6_desc_unsd'])[:32]}"), axis=1)
    sub = sub.sort_values("delta_h1_27_vs_26_m", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(11.8, 6.4))
    y = np.arange(len(sub))
    colors = [BEC_COLORS.get(c, SLATE) for c in sub["bec5_end_use_folded"]]
    ax.barh(y, sub["delta_h1_27_vs_26_m"], height=0.62, color=colors)

    for i, r in sub.iterrows():
        d = r["delta_h1_27_vs_26_m"]
        yoy = r["cnhk_yoy_h1_fy27_vs_h1_fy26_pct"]
        yoy_str = "from ~$0" if yoy > 10000 else f"{yoy:+.0f}%"
        ax.text(
            d + 55,
            i,
            f"+${d:,.0f}M  (${r['cnhk_h1_fy26_m']:,.0f}M → ${r['cnhk_h1_fy27_m']:,.0f}M, {yoy_str})",
            va="center",
            ha="left",
            fontsize=8.4,
            fontweight="bold" if d >= 1000 else "normal",
            color=DARK_TEXT,
        )

    ax.set_yticks(y)
    ax.set_yticklabels(sub["label"], fontsize=9.2)
    ax.set_xlabel("6-Month Import Increase: H1 FY27 minus H1 FY26 (USD Million)")
    ax.set_xlim(0, 5650)
    clean_axes(ax, "x")

    handles = [
        mpatches.Patch(color=NAVY, label="Intermediate (folded)"),
        mpatches.Patch(color=TEAL, label="Capital (folded)"),
        mpatches.Patch(color=CORAL, label="Consumer (folded)"),
    ]
    ax.legend(handles=handles, loc="lower right", fontsize=9.0, frameon=True, facecolor="white", edgecolor="#E2E8F0")

    add_header_footer(
        fig,
        "Top 12 Surging Imports in H1 FY27: Chips, Phone Parts, Batteries & Post-QCO Petrochemicals",
        "Dollar increase in China+HK imports in Apr–Sep 2026 vs Apr–Sep 2025; the top 4 lines alone added +$9.9B in six months.",
        "Source: DGCI&S monthly HS6 imports (Apr–Sep 2025 vs Apr–Sep 2026); UN BEC Rev. 5 folded end-use.",
    )
    fig.subplots_adjust(left=0.31, right=0.97, top=0.84, bottom=0.13)
    fig.savefig(FIG_DIR / "06_top_surges_h1_fy27.png", dpi=300)
    plt.close(fig)


def fig07_asean_rerouting(reroute: pd.DataFrame) -> None:
    rr = reroute[reroute["rerouting_flag"]].head(10).copy()
    short_map = {
        "700719": "700719 · Tempered solar glass ($1.48B)",
        "310210": "310210 · Urea fertiliser ($5.16B)",
        "852351": "852351 · Solid-state storage / SSDs ($1.27B)",
        "392010": "392010 · Polyethylene / solar film ($0.68B)",
        "761699": "761699 · Aluminium articles / frames ($0.82B)",
        "291736": "291736 · Terephthalic acid / PTA ($1.47B)",
        "720712": "720712 · Semi-finished steel ($0.37B)",
        "848610": "848610 · Wafer/boule machines ($0.25B)",
        "761090": "761090 · Aluminium solar structures ($0.76B)",
        "270400": "270400 · Coke & semi-coke ($1.16B)",
    }
    rr["label"] = rr.apply(lambda r: short_map.get(r["hs6"], f"{r['hs6']} · {str(r['hs6_desc_unsd'])[:30]}"), axis=1)
    rr = rr.sort_values("asean5_share_chg_24_26_pp", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(11.8, 6.2))
    y = np.arange(len(rr))

    ax.axvline(0, color=DARK_TEXT, linewidth=1.0)
    ax.barh(y, rr["cnhk_share_chg_24_26_pp"], height=0.58, color=CORAL, alpha=0.88, label="China + HK share change (pp)")
    ax.barh(y, rr["asean5_share_chg_24_26_pp"], height=0.58, color=TEAL, alpha=0.90, label="ASEAN-5 share change (pp)")

    for i, r in rr.iterrows():
        c_chg = r["cnhk_share_chg_24_26_pp"]
        a_chg = r["asean5_share_chg_24_26_pp"]
        ax.text(c_chg - 1.5, i, f"{c_chg:+.1f} pp", va="center", ha="right", fontsize=8.3, fontweight="bold", color=CORAL)
        ax.text(a_chg + 1.5, i, f"{a_chg:+.1f} pp (+${r['asean5_delta_24_26_m']:.0f}M)", va="center", ha="left", fontsize=8.3, fontweight="bold", color=TEAL)

    ax.set_yticks(y)
    ax.set_yticklabels(rr["label"], fontsize=9.1)
    ax.set_xlabel("Change in Share of India's World Imports: FY2023-24 → FY2025-26 (percentage points)")
    ax.set_xlim(-48, 102)
    ax.legend(loc="lower right", fontsize=9.2, frameon=True, facecolor="white", edgecolor="#E2E8F0")
    clean_axes(ax, "x")

    add_header_footer(
        fig,
        "The ASEAN Rerouting Signal: Where China+HK Share Fell, ASEAN-5 Surged Immediately",
        "Top 10 large HS6 lines (World ≥$100M) with China+HK share down ≥3pp & ASEAN-5 share up ≥3pp (FY24→FY26); solar inputs dominate.",
        "Source: DGCI&S HS6 imports. ASEAN-5 = Vietnam, Malaysia, Thailand, Indonesia, Singapore. World FY26 value in parentheses.",
    )
    fig.subplots_adjust(left=0.33, right=0.97, top=0.84, bottom=0.13)
    fig.savefig(FIG_DIR / "07_asean_rerouting_fy24_to_fy26.png", dpi=300)
    plt.close(fig)


def fig08_policy_scorecard(pol_join: pd.DataFrame) -> None:
    picks = [
        ("POL-03", "Solar PV Cells/Modules\n(ALMM List-II, Jun 2026)"),
        ("POL-02", "Tempered Solar Glass\n(ADD China+VN, Dec 2024)"),
        ("POL-01", "Solar Aluminium Frames\n(ADD China, Sep 2024)"),
        ("POL-05", "IT Hardware & Servers\n(HS 8471; IMS, CY25–26)"),
        ("POL-11", "Penicillin / 6-APA / Amox.\n(DGFT MIP, Jan 2026)"),
        ("POL-08", "Flat Steel Products\n(12% Safeguard, Apr 2025)"),
        ("POL-13", "PTA & Polymers\n(14 BIS QCOs Withdrawn, Nov 25)"),
        ("POL-12", "Styrene / Acrylonitrile\n(3 BIS QCOs Withdrawn, Oct 25)"),
    ]
    sub = pol_join.set_index("measure_id").loc[[p[0] for p in picks]].copy()
    sub["label"] = [p[1] for p in picks]
    sub = sub.iloc[::-1].reset_index()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 6.2), sharey=True, gridspec_kw={"width_ratios": [1.18, 1.0]})
    y = np.arange(len(sub))
    h = 0.37

    ax1.barh(y - h / 2, sub["cnhk_share_fy24_pct"], height=h, color="#93C5FD", label="FY2023-24 (Pre-measure)")
    ax1.barh(y + h / 2, sub["cnhk_share_h1_fy27_pct"], height=h, color=NAVY, label="H1 FY27 (Apr–Sep 2026)")
    for i, r in sub.iterrows():
        chg = r["cnhk_share_h1_fy27_pct"] - r["cnhk_share_fy24_pct"]
        col = TEAL if chg < 0 else CORAL
        ax1.text(max(r["cnhk_share_fy24_pct"], r["cnhk_share_h1_fy27_pct"]) + 1.8, i, f"{chg:+.1f} pp", va="center", ha="left", fontsize=9.3, fontweight="bold", color=col)

    ax1.set_yticks(y)
    ax1.set_yticklabels(sub["label"], fontsize=9.6, color=DARK_TEXT)
    ax1.set_xlim(0, 120)
    ax1.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax1.tick_params(axis="x", labelsize=9.8)
    ax1.set_xlabel("China + HK Share of India's Imports (%)", fontsize=10.5)
    ax1.set_title("A. China+HK Share Shift (FY24 → H1 FY27)", loc="left", fontsize=11.2, pad=26)
    ax1.legend(loc="upper left", bbox_to_anchor=(0.0, 1.078), ncol=2, fontsize=9.0)
    clean_axes(ax1, "x")

    ax2.barh(y - h / 2, sub["asean5_share_fy24_pct"], height=h, color="#A7F3D0", label="ASEAN-5 FY2023-24")
    ax2.barh(y + h / 2, sub["asean5_share_h1_fy27_pct"], height=h, color=TEAL, label="ASEAN-5 H1 FY27")
    for i, r in sub.iterrows():
        chg = r["asean5_share_h1_fy27_pct"] - r["asean5_share_fy24_pct"]
        ax2.text(max(r["asean5_share_fy24_pct"], r["asean5_share_h1_fy27_pct"]) + 1.8, i, f"{chg:+.1f} pp", va="center", ha="left", fontsize=9.2, fontweight="bold", color=DARK_TEXT)

    ax2.set_xlim(0, 88)
    ax2.xaxis.set_major_formatter(mtick.PercentFormatter(decimals=0))
    ax2.tick_params(axis="x", labelsize=9.8)
    ax2.set_xlabel("ASEAN-5 Share of India's Imports (%)", fontsize=10.5)
    ax2.set_title("B. ASEAN-5 Substitution / Rerouting Check", loc="left", fontsize=11.2, pad=26)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.0, 1.078), ncol=2, fontsize=9.0)
    clean_axes(ax2, "x")

    fig.text(0.03, 0.968, "What Worked, What Rerouted, and What Rebounded: India's 2024–26 Trade Measures at HS6", fontsize=13.0, fontweight="bold", color=DARK_TEXT, va="top")
    fig.text(0.03, 0.920, "Penicillin MIP & solar ALMM cut China+HK imports by 50–68%, solar duties shifted share to ASEAN-5, and QCO withdrawals triggered a petrochemical surge.", fontsize=9.2, color="#475569", va="top")
    fig.text(0.03, 0.015, "Source: DGCI&S HS6 imports joined to primary-source policy notifications (DGTR, CBIC, MNRE, DGFT, DCPC); see docs/policy_measures_tracker.csv.", fontsize=8.4, color=SLATE, va="bottom")
    fig.subplots_adjust(left=0.255, right=0.975, top=0.79, bottom=0.125, wspace=0.10)
    fig.savefig(FIG_DIR / "08_policy_scorecard_hs6.png", dpi=350)
    plt.close(fig)


def fig09_china_global_partners(gacc: pd.DataFrame) -> None:
    order = ["Hong Kong", "European Union", "United States", "ASEAN", "India", "Vietnam", "Netherlands", "United Kingdom", "Thailand", "Singapore"]
    sub = gacc.set_index("partner").loc[order].iloc[::-1].reset_index()

    fig, ax = plt.subplots(figsize=(11.8, 6.4))
    y = np.arange(len(sub))
    h = 0.36

    ax.barh(y - h / 2, sub["china_balance_2022_usd_b"].fillna(0), height=h, color="#CBD5E1")
    colors_25 = [AMBER if p == "India" else (CORAL if p == "United States" else NAVY) for p in sub["partner"]]
    ax.barh(y + h / 2, sub["china_balance_2025_usd_b"], height=h, color=colors_25)

    for i, r in sub.iterrows():
        v25 = r["china_balance_2025_usd_b"]
        v22 = r["china_balance_2022_usd_b"]
        lbl = f"${v25:.1f}B"
        if pd.notna(v22):
            diff = v25 - v22
            lbl += f"  ({diff:+.1f}B vs 2022)"
        ax.text(
            v25 + 4.5,
            i + h / 2,
            lbl,
            va="center",
            ha="left",
            fontsize=8.6,
            fontweight="bold" if r["partner"] in {"India", "United States", "ASEAN", "Vietnam"} else "normal",
            color="#B45309" if r["partner"] == "India" else (CORAL if r["partner"] == "United States" else DARK_TEXT),
        )

    ax.set_yticks(y)
    ax.set_yticklabels(sub["partner"], fontsize=9.8)
    for tick, p in zip(ax.get_yticklabels(), sub["partner"]):
        if p == "India":
            tick.set_fontweight("bold")
            tick.set_color("#B45309")
    ax.set_xlabel("China's Merchandise Trade Surplus (USD Billion)")
    ax.set_xlim(0, 485)
    handles = [
        mpatches.Patch(color="#CBD5E1", label="CY2022 Surplus (2024 Post Baseline)"),
        mpatches.Patch(color=NAVY, label="CY2025 Surplus (GACC)"),
        mpatches.Patch(color=AMBER, label="India (#2 single-country surplus ex-HK)"),
        mpatches.Patch(color=CORAL, label="United States (tariff contraction)"),
    ]
    ax.legend(handles=handles, loc="lower right", fontsize=8.8, frameon=True, facecolor="white", edgecolor="#E2E8F0")
    clean_axes(ax, "x")

    add_header_footer(
        fig,
        "Global Diversion: US Tariffs Shrank China's US Surplus — ASEAN, Vietnam & India Absorbed the Wave",
        "China's global surplus hit a record $1.19 trillion in CY2025 (up from $878B in CY2022). India is now China's #2 single-country surplus (ex-HK) at $116.1B.",
        "Source: General Administration of Customs of China (GACC, Jan 14, 2026) & CY2022 baseline from 2024 Indian Westerlies post.",
        title_size=13.0,
    )
    fig.subplots_adjust(left=0.17, right=0.97, top=0.84, bottom=0.13)
    fig.savefig(FIG_DIR / "09_china_global_partners_cy2025.png", dpi=300)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    setup_style()

    tb = pd.read_csv(PROC_DIR / "dgcis_trade_balance_summary.csv")
    bec = pd.read_csv(PROC_DIR / "dgcis_imports_bec5_summary.csv")
    hs = pd.read_csv(PROC_DIR / "dgcis_imports_hs6_china_hk_summary.csv", dtype={"hs6": str, "hs4": str, "hs2": str})
    sec = pd.read_csv(AN_DIR / "sector_spotlights_hs6.csv")
    surges = pd.read_csv(AN_DIR / "surges_fy26_and_h1_fy27.csv", dtype={"hs6": str})
    reroute = pd.read_csv(AN_DIR / "asean_rerouting_check.csv", dtype={"hs6": str})
    pol_join = pd.read_csv(AN_DIR / "policy_before_after_hs6.csv")
    gacc = pd.read_csv(REF_DIR / "china_major_partners_cy2025.csv")

    fig01_headline_trade_balance(tb)
    fig02_bec_stacked_bar(bec)
    fig03_dependence_bubble(hs)
    fig04_dependence_shift(hs)
    fig05_sector_spotlights(sec)
    fig06_top_surges_h1(surges)
    fig07_asean_rerouting(reroute)
    fig08_policy_scorecard(pol_join)
    fig09_china_global_partners(gacc)

    pngs = sorted(FIG_DIR.glob("*.png"))
    print(f"Regenerated {len(pngs)} polished figures at 300 dpi:")
    for p in pngs:
        print(f"  {p.relative_to(REPO_ROOT)} ({p.stat().st_size / 1e3:.0f} KB)")


if __name__ == "__main__":
    main()
