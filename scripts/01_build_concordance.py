"""Build the HS2022 -> UN BEC Rev. 5 concordance table (`data/reference/hs2022_to_bec5.csv`).

Methodology:
1. Start from the complete universe of 5,613 HS2022 6-digit codes in UNSD's
   `HS2022toHS2017ConversionAndCorrelationTables.xlsx` and
   `HS2022toBEC5ConversionAndCorrelationTables.xlsx`.
2. Join each HS2022 code's HS2017 correlate to the existing UNSD `hs2017_to_bec5.csv`
   table (which carries both `BEC5Code1` and `BEC5Code2` for dual-use hybrid goods
   such as CAP/CONS laptops and INT/CONS parts).
3. Resolution rule:
   - Where official UNSD `HS2022 -> BEC5` matches `HS2017 -> BEC5`'s primary code
     (`BEC5Code1`), inherit the full HS2017 BEC5 metadata including dual-use
     `BEC5Code2` and hybrid `BEC5EndUse` (preserving exact comparability with the
     2024 article's hybrid hierarchy).
   - Where UNSD `HS2022 -> BEC5` gives only a coarse 2-digit prefix (e.g. `11`, `31`)
     while the HS2017 parent has a full BEC5 code in the same top-level category,
     retain the more specific HS2017 BEC5 classification.
   - Where UNSD `HS2022 -> BEC5` assigns a genuinely different primary BEC5 code
     (notably new HS2022 lines such as flat-panel display modules `8524xx` and
     semiconductor-based transducers `854151`/`854159`, which UNSD maps to `611220`
     = INT rather than their HS2017 smartphone proxy `851712`), use official UNSD
     `HS2022 -> BEC5`.
4. Apply documented author/national rules:
   - `851713` (Smartphones): `CONS` (per author's explicit classification and 2024 post).
   - Retired HS2017 codes still present in FY2022-23 DGCI&S records: appended directly
     from `hs2017_to_bec5.csv`.
   - India Chapter 98 national codes (`980100` Project Goods -> `CAP` as in 2024;
     `980200` Lab Chemicals -> `INT`; `980410` Drugs & Medicines -> `CONS`) and
     legacy `293731` (Epinephrine -> `INT`).
5. Compute `bec5_end_use_folded` using the 2024 article's hierarchy (first-listed
   use wins: e.g. `CAP/CONS` -> `CAP`, `INT/CONS` -> `INT`, `CONS/CAP` -> `CONS`).
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
REF_DIR = REPO_ROOT / "data" / "reference"
UNSD_DIR = REF_DIR / "unsd"

BEC5_CATEGORIES = {
    "1": "1. Agriculture, forestry, fishing, food, beverages, tobacco",
    "2": "2. Mining, quarrying, refinery, fuels, chemicals, electricity, water, waste treatment",
    "3": "3. Construction, wood, glass, stone, basic metals, housing, electrical appliances, furniture",
    "4": "4. Textile, apparel, shoes",
    "5": "5. Transport equipment and services, travel, postal services",
    "6": "6. ICT, media, computers, business and financial services",
    "7": "7. Health, pharmaceuticals, education, cultural, sport",
    "8": "8. Government, military and other",
}


def load_h6_descriptions() -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """Load official UNSD HS2022 descriptions at HS2, HS4, and HS6 levels."""
    with open(UNSD_DIR / "H6.json", encoding="utf-8-sig") as f:
        items = json.load(f)["results"]

    hs2_desc, hs4_desc, hs6_desc = {}, {}, {}
    for row in items:
        code = str(row["id"]).strip()
        text = str(row["text"]).strip()
        # Strip leading "<code> - " prefix from UN Comtrade labels
        prefix = f"{code} - "
        clean = text[len(prefix) :] if text.startswith(prefix) else text
        lvl = row.get("aggrlevel")
        if lvl == 2:
            hs2_desc[code] = clean
        elif lvl == 4:
            hs4_desc[code] = clean
        elif lvl == 6:
            hs6_desc[code] = clean
    return hs2_desc, hs4_desc, hs6_desc


def bec_code_to_single_enduse(code: str, lookup: dict[str, str]) -> str | None:
    """Map a single UNSD BEC Rev. 5 code to INT / CAP / CONS."""
    if not code or code == "nan":
        return None
    if code in lookup:
        return lookup[code]
    # In BEC Rev. 5, the 3rd digit encodes SNA end-use: 1=INT, 2=CAP, 3=CONS
    if len(code) >= 3:
        d3 = code[2]
        if d3 == "1":
            return "INT"
        if d3 == "2":
            return "CAP"
        if d3 == "3":
            return "CONS"
    return None


def main() -> None:
    hs2_desc_map, hs4_desc_map, hs6_desc_map = load_h6_descriptions()

    c_bec = pd.read_excel(
        UNSD_DIR / "HS2022toBEC5ConversionAndCorrelationTables.xlsx",
        sheet_name="HS2022 to BEC5 Conversions",
        dtype=str,
    )
    c_17 = pd.read_excel(
        UNSD_DIR / "HS2022toHS2017ConversionAndCorrelationTables.xlsx",
        sheet_name="HS2022-HS2017 Conversions",
        dtype=str,
    )
    h17 = pd.read_csv(REF_DIR / "hs2017_to_bec5.csv", dtype=str)

    c_bec.columns = ["hs6", "bec5_unsd22"]
    c_17.columns = ["hs6", "hs2017_correlate"]
    c_bec["hs6"] = c_bec["hs6"].str.strip().str.zfill(6)
    c_bec["bec5_unsd22"] = c_bec["bec5_unsd22"].str.strip()
    c_17["hs6"] = c_17["hs6"].str.strip().str.zfill(6)
    c_17["hs2017_correlate"] = c_17["hs2017_correlate"].str.strip().str.zfill(6)

    for col in [
        "HS6",
        "HS6Desc",
        "BEC5Code1",
        "BEC5Code2",
        "BEC5Category",
        "BEC5EndUse",
        "BEC5Processing",
        "BEC5Specification",
        "BEC5Durability",
    ]:
        h17[col] = h17[col].astype("string").str.strip()
    h17["HS6"] = h17["HS6"].str.zfill(6)

    # Single-use BEC5 code -> end-use lookup from official HS2017->BEC5 table
    single_use_map: dict[str, str] = {}
    for _, r in h17[h17["BEC5Code2"].isna() & h17["BEC5Code1"].notna() & h17["BEC5EndUse"].notna()].iterrows():
        single_use_map[str(r["BEC5Code1"])] = str(r["BEC5EndUse"])

    # Merge HS2022 universe
    m = c_17.merge(c_bec, on="hs6", how="outer")
    m = m.merge(
        h17[
            [
                "HS6",
                "HS6Desc",
                "BEC5Code1",
                "BEC5Code2",
                "BEC5Processing",
                "BEC5Specification",
                "BEC5Durability",
                "BEC5EndUse",
            ]
        ].rename(columns={"HS6": "hs17_key", "HS6Desc": "hs17_desc"}),
        left_on="hs2017_correlate",
        right_on="hs17_key",
        how="left",
    )

    records = []
    for _, r in m.iterrows():
        hs6 = r["hs6"]
        b22 = str(r["bec5_unsd22"]) if pd.notna(r["bec5_unsd22"]) else ""
        b17 = str(r["BEC5Code1"]) if pd.notna(r["BEC5Code1"]) else ""
        b17_2 = str(r["BEC5Code2"]) if pd.notna(r["BEC5Code2"]) else ""
        end17 = str(r["BEC5EndUse"]) if pd.notna(r["BEC5EndUse"]) else ""

        if hs6 == "851713":
            # Author explicit classification (consistent with 2024 post)
            bec1, bec2 = "613202", ""
            end_use = "CONS"
            proc, spec, dur = "", "", "DURABLE"
            src = "author_override_2024"
            note = "Smartphones classified as Consumer Goods (CONS) per author rule & 2024 post"
        elif b22 and b22 == b17 and end17:
            bec1, bec2 = b17, b17_2
            end_use = end17
            proc = str(r["BEC5Processing"]) if pd.notna(r["BEC5Processing"]) else ""
            spec = str(r["BEC5Specification"]) if pd.notna(r["BEC5Specification"]) else ""
            dur = str(r["BEC5Durability"]) if pd.notna(r["BEC5Durability"]) else ""
            src = "unsd_hs2022_hs2017_exact"
            note = ""
        elif b22 and len(b22) <= 2 and end17 and b17.startswith(b22[0]):
            # Coarse 2-digit prefix in UNSD HS2022->BEC5 (e.g. '11', '31'); HS2017 has full code
            bec1, bec2 = b17, b17_2
            end_use = end17
            proc = str(r["BEC5Processing"]) if pd.notna(r["BEC5Processing"]) else ""
            spec = str(r["BEC5Specification"]) if pd.notna(r["BEC5Specification"]) else ""
            dur = str(r["BEC5Durability"]) if pd.notna(r["BEC5Durability"]) else ""
            src = "unsd_hs2017_refined_from_prefix"
            note = f"UNSD HS2022->BEC5 had coarse prefix '{b22}'; refined via HS2017 ({b17})"
        elif b22:
            resolved = bec_code_to_single_enduse(b22, single_use_map)
            bec1, bec2 = b22, ""
            end_use = resolved if resolved else "UNCLASSIFIED"
            proc, spec, dur = "", "", ""
            src = "unsd_hs2022_direct" if resolved else "unclassified"
            note = f"UNSD HS2022->BEC5={b22} (differs from HS2017 correlate {r['hs2017_correlate']} -> {b17})"
        else:
            # E.g. monetary gold 710820 / coin 711890 (no BEC5 assignment in UNSD)
            bec1, bec2 = "", ""
            end_use = "UNCLASSIFIED"
            proc, spec, dur = "", "", ""
            src = "unclassified"
            note = "No BEC Rev. 5 code in UNSD HS2022 table (monetary gold/coin/unspecified)"

        cat = BEC5_CATEGORIES.get(bec1[0], "") if bec1 else ""
        folded = end_use.split("/")[0] if end_use else "UNCLASSIFIED"
        records.append(
            {
                "hs6": hs6,
                "hs4": hs6[:4],
                "hs2": hs6[:2],
                "hs2_desc": hs2_desc_map.get(hs6[:2], ""),
                "hs4_desc": hs4_desc_map.get(hs6[:4], ""),
                "hs6_desc_unsd": hs6_desc_map.get(hs6, str(r["hs17_desc"]) if pd.notna(r["hs17_desc"]) else ""),
                "hs2017_correlate": str(r["hs2017_correlate"]) if pd.notna(r["hs2017_correlate"]) else "",
                "bec5_code1": bec1,
                "bec5_code2": bec2,
                "bec5_category": cat,
                "bec5_end_use": end_use,
                "bec5_end_use_folded": folded,
                "bec5_processing": proc,
                "bec5_specification": spec,
                "bec5_durability": dur,
                "mapping_source": src,
                "mapping_note": note,
            }
        )

    out = pd.DataFrame(records)
    existing_hs6 = set(out["hs6"])

    # Append retired HS2017 codes (not in HS2022, needed for FY2022-23 historical records)
    retired_rows = []
    for _, r in h17[~h17["HS6"].isin(existing_hs6)].iterrows():
        hs6 = str(r["HS6"])
        bec1 = str(r["BEC5Code1"]) if pd.notna(r["BEC5Code1"]) else ""
        bec2 = str(r["BEC5Code2"]) if pd.notna(r["BEC5Code2"]) else ""
        end_use = str(r["BEC5EndUse"]) if pd.notna(r["BEC5EndUse"]) else "UNCLASSIFIED"
        cat = BEC5_CATEGORIES.get(bec1[0], "") if bec1 else ""
        retired_rows.append(
            {
                "hs6": hs6,
                "hs4": hs6[:4],
                "hs2": hs6[:2],
                "hs2_desc": hs2_desc_map.get(hs6[:2], ""),
                "hs4_desc": hs4_desc_map.get(hs6[:4], ""),
                "hs6_desc_unsd": str(r["HS6Desc"]) if pd.notna(r["HS6Desc"]) else "",
                "hs2017_correlate": hs6,
                "bec5_code1": bec1,
                "bec5_code2": bec2,
                "bec5_category": cat,
                "bec5_end_use": end_use,
                "bec5_end_use_folded": end_use.split("/")[0],
                "bec5_processing": str(r["BEC5Processing"]) if pd.notna(r["BEC5Processing"]) else "",
                "bec5_specification": str(r["BEC5Specification"]) if pd.notna(r["BEC5Specification"]) else "",
                "bec5_durability": str(r["BEC5Durability"]) if pd.notna(r["BEC5Durability"]) else "",
                "mapping_source": "unsd_hs2017_retired",
                "mapping_note": "Retired HS2017 code retained for FY2022-23 transition records",
            }
        )

    # Append India national Chapter 98 & legacy HS2012 codes encountered in DGCI&S
    national_codes = [
        ("980100", "Project goods (India national tariff Chapter 98)", "CAP", "india_ch98_national", "Mapped to CAP as in 2024 post"),
        ("980200", "Laboratory chemicals (India national tariff Chapter 98)", "INT", "india_ch98_national", "Industrial/lab input mapped to INT"),
        ("980410", "Drugs and medicines for personal use (India national tariff Chapter 98)", "CONS", "india_ch98_national", "Personal-use medicines mapped to CONS"),
        ("293731", "Epinephrine (retired HS2007/2012 pharma API code)", "INT", "legacy_hs_manual", "Pharma API intermediate mapped to INT"),
    ]
    for hs6, desc, end_use, src, note in national_codes:
        if hs6 not in existing_hs6:
            retired_rows.append(
                {
                    "hs6": hs6,
                    "hs4": hs6[:4],
                    "hs2": hs6[:2],
                    "hs2_desc": hs2_desc_map.get(hs6[:2], "India national tariff codes (Chapter 98)"),
                    "hs4_desc": hs4_desc_map.get(hs6[:4], ""),
                    "hs6_desc_unsd": desc,
                    "hs2017_correlate": "",
                    "bec5_code1": "",
                    "bec5_code2": "",
                    "bec5_category": "",
                    "bec5_end_use": end_use,
                    "bec5_end_use_folded": end_use,
                    "bec5_processing": "",
                    "bec5_specification": "",
                    "bec5_durability": "",
                    "mapping_source": src,
                    "mapping_note": note,
                }
            )

    out = pd.concat([out, pd.DataFrame(retired_rows)], ignore_index=True)
    out = out.sort_values("hs6").reset_index(drop=True)

    assert out["hs6"].is_unique, "Duplicate HS6 codes found in concordance!"
    assert (out["hs6"].str.len() == 6).all(), "Non-6-digit HS6 code found!"

    dest = REF_DIR / "hs2022_to_bec5.csv"
    out.to_csv(dest, index=False)

    print(f"Wrote {dest} ({len(out):,} rows)")
    print("\nMapping source breakdown:")
    print(out["mapping_source"].value_counts().to_string())
    print("\nDetailed BEC5 end-use breakdown (HS2022 + retired + Ch98):")
    print(out["bec5_end_use"].value_counts().to_string())


if __name__ == "__main__":
    main()
