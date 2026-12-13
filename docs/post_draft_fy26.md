# China's Share in India's Imports — Two Years On

*A full FY2025-26 and H1 FY27 refresh of the [May 2024 Indian Westerlies analysis](https://indianwesterlies.substack.com/p/chinas-share-in-indias-importshtml) — covering China + Hong Kong across all 236 import partners (5,304 HS6 products), targeted 8-digit ITC-HS unit-value forensics across 11 key Asian suppliers (10,757 HS8 lines), 15 trade-policy measures, and China's record $1.19 trillion global surplus.*

> **Draft Status — Complete (Stage 1 HS6 + Stage 2 HS8 verified):** Every number, table, unit value, and chart in this draft is audited directly against cleaned DGCI&S HS6 (236 countries) and HS8 (11 Asian partners, exact USD + Quantity + Unit, reconciling to `$0.00` against HS6 across all 36 spotlight lines) trade files covering FY2022-23 through FY2025-26 plus monthly April–September 2025 and April–September 2026.

---

In May 2024, I wrote a long post dissecting India's $101.7 billion import bill from China using FY2023-24 data. The core argument was straightforward and, at the time, slightly unfashionable: India was not being flooded with Chinese Diwali lights and plastic toys. Roughly 71% of what India bought from China was intermediate goods, another 22% was capital goods, and barely 7% was consumer goods. Imports were rising largely because global supply chains — starting with smartphones and electronics — were plugging into India, and those factories needed Chinese components and machinery to run. The right response was not blanket protectionism; it was selective, WTO-compliant trade remedies where genuine dumping occurred, alongside a close watch on Chinese overcapacity spilling out after US and EU tariff walls went up.

Two and a half years later, we have two more full financial years of data (FY2024-25 and FY2025-26), six months of monthly data for the current fiscal year (April–September 2026, or H1 FY27), full 8-digit quantity and unit-price data across China, Hong Kong, ASEAN, and East Asia, a live experiment in US "Liberation Day" tariffs, China's first-ever $1.19 trillion annual trade surplus, and fifteen major Indian trade-policy interventions ranging from solar ALMM mandates and steel safeguards to a Minimum Import Price on Penicillin and the sudden withdrawal of 32 BIS Quality Control Orders on petrochemicals.

So what actually changed?

Four things jump straight out of the data:

1. **The headline bill didn't plateau — it accelerated.** Counting China and Hong Kong together ("China+HK"), India's imports climbed from **$122.1 billion in FY2023-24** to **$155.9 billion in FY2025-26** — crossing **20.1% of India's total merchandise imports**. In the first half of FY27 (Apr–Sep 2026), imports jumped another **24.4% YoY to $92.8 billion**, pushing China+HK's share to **21.2%** and its share of India's entire merchandise trade deficit to **42.8%** (`-$76.3 billion` in six months).
2. **The 2024 composition thesis didn't just hold — it sharpened.** Intermediate goods climbed from 72.9% of China+HK imports in FY24 to **74.3% in FY26** and **76.6% in H1 FY27**. Consumer goods fell below **5%** (`4.8%` in H1 FY27) and actually *shrank* in absolute dollars (`$4.50B → $4.43B`). Even if you strip out Hong Kong's $10 billion Chapter 71 bullion and diamond trade entirely, intermediates are still **76.0%** in H1 FY27.
3. **HS8 quantity and price data flips several lazy narratives on their head.** Memory chips (`85423200`) surged `+225%` in dollars not because India tripled chip volumes, but because global unit prices nearly **tripled (`+191%`, `$9.70 → $28.23`)** on `+12%` volume. Laptops (`84713010`) looked flat in dollars only because average unit prices jumped `+38%` (`$515 → $711`) — physical unit shipments from China actually **fell `-31.3%`** under IMS. And when India lifted BIS QCOs on Styrene and PTA, China captured 58%–64% of the market **at or above South Korean and ASEAN market prices**, not via below-market dumping. Real price-crash surges sit elsewhere: **silicon wafers (`-78%` vs FY24 to `$6.39/kg`)**, **electric cars (`-55%`, `+425%` volume)**, **electric scooters (`$151/unit`)**, **embroidery machines (`-51%`)**, and **rare-earth magnets (`-44%`)**.
4. **India's 2024–26 policy toolkit produced sharp, measurable results — and an equally sharp lesson in supply-chain plumbing.** Where India used hard procurement or price floors — ALMM List-II on solar PV cells, and the January 2026 MIP on Penicillin/6-APA/Amoxicillin — China+HK imports fell **50% to 68%** within months (and Penicillin-G landed prices snapped right back to the `₹2,216/kg` floor by September 2026). Where India slapped anti-dumping duties on China alone (solar glass, solar aluminium frames), Malaysia and Indonesia priced right inside India's exact `$577/MT` ADD arbitrage wedge almost immediately.

Let's walk through the numbers.

---

### A quick note on why China and Hong Kong are counted together

In the 2024 post, I used China-only numbers from TradeStat (`$101.70B` in FY2023-24; our fresh DGCI&S pull gives `$101.73B` — a reconciliation difference of `+0.025%`). This time, the headline series throughout is **China + Hong Kong ("China+HK")**.

Why? Because DGCI&S records imports by **Country of Consignment**, and Hong Kong is mainland China's primary re-export and invoice-routing hub for electronics. In FY2025-26, India imported **$24.32 billion** from Hong Kong: **$12.07 billion (49.6%)** was Chapters 84 and 85 (integrated circuits, displays, telecom parts, computer parts — the exact same Greater China electronics stack), while **$10.01 billion (41.1%)** was Chapter 71 (semi-manufactured silver, gold, and diamonds).

Leaving Hong Kong out understates India's real electronics exposure to China by more than $12 billion a year. Counting it in without flagging Chapter 71 would blur bullion trading with industrial supply chains. So in our clean master dataset, China and Hong Kong are stored separately: we report **China+HK** as the headline everywhere, and explicitly show **China-only** and **China+HK ex-Chapter 71** memos wherever bullion distorts the picture.

---

## 1. The Headline Numbers: Crossing One-Fifth of India's Imports

![Headline Trade Balance FY23 to H1 FY27](../figures/01_headline_trade_balance_fy23_h1fy27.png)

Four years ago, in FY2022-23, China+HK accounted for **16.3%** of India's merchandise imports (`$116.8B`) and **34.6%** of India's merchandise trade deficit (`-$91.6B`). Look at what has happened since:

| Metric (China + Hong Kong) | FY2022-23 | FY2023-24 | FY2024-25 | FY2025-26 | H1 FY26 (Apr–Sep 25) | H1 FY27 (Apr–Sep 26) | H1 YoY |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Imports from China+HK ($B)** | 116.78 | 122.10 | 133.17 | **155.94** | 74.58 | **92.81** | **+24.4%** |
| — *of which: Mainland China ($B)* | 98.51 | 101.73 | 113.45 | 131.62 | 62.86 | 80.36 | +27.8% |
| — *of which: Hong Kong ($B)* | 18.27 | 20.37 | 19.73 | 24.32 | 11.72 | 12.45 | +6.2% |
| **Exports to China+HK ($B)** | 25.20 | 24.90 | 20.32 | **27.55** | 12.13 | **16.49** | **+35.9%** |
| **Trade Deficit with China+HK ($B)** | -91.58 | -97.20 | -112.86 | **-128.39** | -62.46 | **-76.32** | **+22.2%** |
| **Import-to-Export Ratio** | 4.63× | 4.90× | 6.55× | 5.66× | 6.15× | 5.63× | — |
| **China+HK Share of World Imports** | 16.31% | 18.12% | 18.47% | **20.10%** | 19.83% | **21.20%** | +137 bps |
| **China+HK Share of India's Deficit** | 34.57% | 41.03% | 39.81% | **38.41%** | 39.81% | **42.81%** | +300 bps |

A few details worth noticing before jumping to conclusions:

- **Mainland China itself is doing the heavy lifting in FY27.** While Hong Kong grew a modest `+6.2%` YoY in H1 FY27 (held back by a `-22.4%` drop in Chapter 71 bullion/diamonds), direct imports from mainland China jumped **+27.8% YoY** to **$80.36 billion** in six months — putting China-only imports on an annualised run-rate north of **$160 billion** even before counting Hong Kong.
- **Exports actually bounced back — and still barely dented the gap.** India's exports to China+HK recovered sharply in FY26 (`$27.55B`, up 35.6% from FY25's trough of `$20.32B`) and kept climbing in H1 FY27 (`$16.49B`, `+35.9%` YoY). That brought the import-to-export ratio down from a grim `6.55×` in FY25 to `5.63×` in H1 FY27. The problem is base arithmetic: when imports are nearly six times exports, exports growing 36% still leaves the six-month deficit `$13.9 billion` wider than a year ago.
- **For comparison, ASEAN-5 and East Asia-3 look very different.** Over the same four years, ASEAN-5 (Vietnam, Malaysia, Thailand, Indonesia, Singapore) stayed flat at **11.0%–11.9%** of India's imports (`$86.7B` in FY26; `$48.2B` in H1 FY27), while East Asia-3 (Japan, South Korea, Taiwan) ticked up from `6.4%` to **`7.9%`** in H1 FY27 (`$34.6B`) — largely because Taiwan became India's #1 supplier of AI and data-centre servers.

---

## 2. What We Buy: Not Consumer Dumping — Even More Industrial Than in 2024

To map every HS6 product to its economic end-use, we built an audited **HS2022 → UN BEC Rev. 5** concordance directly from official UNSD correlation tables, preserving the 2024 post's dual-use hybrid hierarchy (`INT/CONS`, `CAP/CONS`, etc.) and keeping smartphones (`851713`) in Consumer Goods. Coverage is **99.9999%** of China+HK import value (`$0.14M` unclassified out of `$155.94B`).

For the stacked bar chart below, we fold the six dual-use hybrids into their first-listed end-use (exactly as in the 2024 chart). Right underneath it, Table 1 keeps the full 9-class breakdown visible so nothing is hidden inside the folds.

![BEC Rev. 5 Stacked Bar FY23 to H1 FY27](../figures/02_bec_stacked_bar_fy23_h1fy27.png)

### Table 1: India's Imports from China + Hong Kong by UN BEC Rev. 5 Class (USD Million)

| BEC Rev. 5 End-Use Class | FY2022-23 | FY2023-24 | FY2024-25 | FY2025-26 | FY26 Share | H1 FY26 | H1 FY27 | H1 FY27 Share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Intermediate (Pure)** | 74,870 | 81,165 | 90,076 | 106,487 | 68.3% | 50,785 | 65,954 | 71.1% |
|   ↳ Intermediate / Consumer *(hybrid)* | 6,789 | 5,951 | 5,494 | 6,691 | 4.3% | 3,025 | 3,524 | 3.8% |
|   ↳ Intermediate / Capital *(hybrid)* | 1,892 | 1,941 | 2,008 | 2,749 | 1.8% | 1,233 | 1,590 | 1.7% |
| **Subtotal: Intermediate (Folded)** | **83,551** | **89,057** | **97,578** | **115,927** | **74.3%** | **55,042** | **71,067** | **76.6%** |
| **Capital (Pure)** | 18,235 | 18,655 | 21,040 | 24,933 | 16.0% | 11,551 | 13,642 | 14.7% |
|   ↳ Capital / Consumer *(hybrid — e.g. laptops)* | 6,311 | 5,961 | 6,411 | 6,211 | 4.0% | 3,367 | 3,521 | 3.8% |
|   ↳ Capital / Intermediate *(hybrid)* | 153 | 189 | 225 | 261 | 0.2% | 127 | 150 | 0.2% |
| **Subtotal: Capital (Folded)** | **24,699** | **24,806** | **27,676** | **31,405** | **20.1%** | **15,045** | **17,312** | **18.6%** |
| **Consumer (Pure — incl. smartphones)** | 5,723 | 5,744 | 5,159 | 5,647 | 3.6% | 3,098 | 2,819 | 3.0% |
|   ↳ Consumer / Intermediate *(hybrid)* | 1,576 | 1,353 | 1,534 | 1,507 | 1.0% | 740 | 676 | 0.7% |
|   ↳ Consumer / Capital *(hybrid)* | 1,231 | 1,139 | 1,228 | 1,458 | 0.9% | 658 | 932 | 1.0% |
| **Subtotal: Consumer (Folded)** | **8,531** | **8,236** | **7,921** | **8,612** | **5.5%** | **4,496** | **4,428** | **4.8%** |
| **Grand Total (China + Hong Kong)** | **116,781** | **122,098** | **133,175** | **155,944** | **100.0%** | **74,584** | **92,808** | **100.0%** |

*Memo — Mainland China only (FY25-26 folded):* **72.0% INT / 22.4% CAP / 5.7% CONS** (`$131.62B`).  
*Memo — China+HK ex-Chapter 71 bullion/diamonds:* FY25-26 = **72.7% INT / 21.6% CAP / 5.8% CONS** (`$145.44B`); H1 FY27 = **76.0% INT / 19.3% CAP / 4.8% CONS**.

Look at the slope of that blue bar:

- **Pure intermediates alone** crossed **71.1%** of China+HK imports in H1 FY27 (`$65.95B` in six months). Folded intermediates rose every single year without interruption: `71.5% → 72.9% → 73.3% → 74.3% → 76.6%`.
- **Capital goods** stayed remarkably steady in dollar growth (`$24.7B` in FY23 to `$31.4B` in FY26, and `$17.3B` in H1 FY27, `+15.1%` YoY), driven by static converters, electric motor parts, shuttleless textile looms, embroidery machinery, and semiconductor assembly equipment.
- **Consumer goods are shrinking into a rounding error.** Across four full years, folded consumer imports sat essentially flat at `$7.9B–$8.6B` while total imports grew by `$39 billion`. In H1 FY27, consumer goods actually *fell* (`$4.50B → $4.43B`, `-1.5%` YoY) — pulled down by a `-63.2%` drop in finished smartphones (`851713`) and a `-33.3%` drop in headphones/earphones (`851830`), even as imported electric cars (`870380`) rose from `$17M` in FY24 to `$261M` in H1 FY27 alone.

In plain English: **95.2% of what India imported from China and Hong Kong in H1 FY27 went into Indian factories, construction sites, power grids, telecom towers, and assembly lines** — not retail shelves. Any policy argument that still frames the China deficit around "boycotting consumer trinkets" is arguing about less than five cents on the dollar.

---

## 3. How Dependent Are We? Concentration Broadened, Then Bifurcated

Saying "China is 20% of India's imports" hides the real vulnerability. Nobody loses sleep because China supplies 3.9% of India's unwrought gold or 21% of India's urea. What keeps industrial planners awake is **product-level concentration** — categories where China+HK supplies more than half, or more than 80%, of everything India imports.

Figure 3 plots every single HS6 product where India imported at least **$30 million** from China+HK in FY2025-26 (`644` products), comparing dollar size on the vertical log axis against China+HK's share of India's world imports on the horizontal axis.

![Dependence Bubble Map FY26](../figures/03_dependence_bubble_fy26.png)

Look at the summary counts across all `~4,280` HS6 lines India buys from China+HK:

| Concentration Tier (China+HK Share of World Imports) | FY2022-23 | FY2023-24 | FY2024-25 | FY2025-26 | H1 FY26 | H1 FY27 |
|---|---:|---:|---:|---:|---:|---:|
| **≥ 50% Share — Number of HS6 Products** | 1,496 | 1,558 | 1,645 | **1,671** | 1,658 | **1,693** |
| **≥ 50% Share — Value ($B, % of China+HK)** | $71.8B (61.5%) | $72.1B (59.1%) | $81.8B (61.4%) | **$95.2B (61.1%)** | $46.8B (62.7%) | **$59.2B (63.8%)** |
| **≥ 80% Share — Number of HS6 Products** | 632 | 678 | 698 | **722** | 724 | **769** |
| **≥ 80% Share — Value ($B, % of China+HK)** | $25.9B (22.2%) | $26.9B (22.0%) | $29.6B (22.2%) | **$25.7B (16.5%)** | $15.1B (20.2%) | **$25.3B (27.3%)** |

Wait — why did the dollar value in the **≥80% bucket** dip temporarily in FY26 (`$29.6B → $25.7B`) and then shoot straight back up to **`$25.3B` in just six months of H1 FY27 (27.3% of all China+HK imports)**?

Because **three giant HS6 lines crossed the 80% line in opposite directions**, and you can watch them move in real time in Figure 4:

![Dependence Shift FY24 to H1 FY27](../figures/04_dependence_shift_fy24_to_h1fy27.png)

- **Moving *down* across the 80% threshold:**
  - **Laptops (`847130`, $5.2B in FY26)** dropped from `83.3%` in FY24 (and `86.9%` in FY25) to `77.5%` in FY26 and **`71.0%`** in H1 FY27, as the IT Hardware Import Management System (IMS) nudged incremental sourcing toward Singapore and Vietnam.
  - **Solar PV cells (`854142`, $1.9B in FY26)** collapsed from `62.1%` in FY26 to **`19.7%`** in H1 FY27 after MNRE's ALMM List-II took effect in June 2026.
  - **Tempered solar glass (`700719`)** and **aluminium solar frames (`761090`)** dropped 40 pp and 25 pp respectively after ADDs — though as we'll see in Section 7, ASEAN-5 caught most of that drop.
  - **Penicillins & 6-APA (`294110`)** fell from `92.5%` to **`81.0%`** — still above 80%, but half the dollar volume.
- **Moving *up* into the ≥80% danger zone:**
  - **Phone & telecom parts (`851779`, $11.8B in FY26)** — India's single largest Chinese import line — jumped from `51.5%` in FY24 to `71.1%` in FY26 and crossed into extreme dependence at **`89.2%`** in H1 FY27 (`$8.17B` in six months!). That single line explains why the ≥80% bucket exploded in H1 FY27.
  - **Lithium-ion batteries (`850760`, $4.3B in FY26)** tightened from `84.9%` to **`91.2%`** in FY26 (`88.9%` in H1 FY27).
  - **OLED display modules (`852412`)** went from `16.1%` in FY24 to `65.2%` in FY26 to **`80.7%`** in H1 FY27.
  - **Styrene monomer (`290250`)** jumped from literally **`0.0%`** under a BIS QCO to **`64.4%`** in H1 FY27 the moment the QCO was withdrawn.

The breadth of dependence has widened relentlessly every year since FY23 (`632 → 678 → 698 → 722 → 769` products above 80%). India is diversifying out of *some* yesterday-battleground lines (laptops, solar cells, penicillins) while simultaneously locking deeper into *today's* industrial scale-up lines (phone assemblies, OLED panels, lithium-ion cells, and motors).

---

## 4. What Sits at the Top: FY2023-24 vs FY2025-26

In the 2024 post, I ran a dozen separate tables for pure and hybrid classes. To keep this readable, here are the **Top 10 items** in each folded class with their FY24 rank right next to their FY26 rank, plus the **Top 10 ≥80% extreme-dependence products**. (The full 12-item and 15-item tables live in [`tables_for_post.md`](../data/processed/analysis/tables_for_post.md) in the repo.)

### Top 10 Intermediate Goods (FY2025-26, China + HK)

| FY26 Rank (FY24) | HS6 | Product | FY24 ($M) | FY26 ($M) | China+HK Share FY26 | H1 FY27 ($M) | H1 YoY |
|---:|---|---|---:|---:|---:|---:|---:|
| **1 (2)** | `851779` | Phone & telecom parts (excl. aerials) | 5,656 | **11,799** | 71.1% | 8,166 | +71.7% |
| **2 (1)** | `854231` | Integrated circuits: processors & controllers | 5,882 | **6,811** | 38.8% | 4,880 | +37.6% |
| **3 (5)** | `850760` | Lithium-ion batteries & accumulators | 2,498 | **4,285** | 91.2% | 3,367 | +79.5% |
| **4 (7)** | `854232` | Integrated circuits: memory chips | 2,325 | **3,556** | 52.4% | 5,339 | +224.6% |
| **5 (8)** | `854239` | Other integrated circuits | 2,199 | **3,424** | 63.8% | 2,148 | +11.7% |
| **6 (13)** | `710692` | Semi-manufactured silver *(91% HK)* | 1,045 | **3,421** | 30.8% | 344 | -75.5% |
| **7 (51)** | `710812` | Unwrought non-monetary gold *(99% HK)* | 250 | **2,800** | 3.9% | 477 | -53.6% |
| **8 (4)** | `710239` | Worked non-industrial diamonds *(100% HK)* | 2,874 | **2,670** | 45.8% | 1,399 | +26.0% |
| **9 (9)** | `847330` | Computer parts & accessories | 1,360 | **2,063** | 55.4% | 1,223 | +33.6% |
| **10 (12)** | `854142` | Solar PV cells (unassembled) | 1,046 | **1,899** | 62.1% | 322 | -67.2% |

Look at rank #4 (`854232` Memory ICs): in just six months of H1 FY27, India imported **$5.34 billion** of memory chips from China+HK — already **50% more than all of FY26**, crossing **$1.19 billion in September 2026 alone**.

### Top 10 Capital Goods (FY2025-26, China + HK)

| FY26 Rank (FY24) | HS6 | Product | Class | FY24 ($M) | FY26 ($M) | Share FY26 | H1 FY27 ($M) | H1 YoY |
|---:|---|---|---|---:|---:|---:|---:|---:|
| **1 (1)** | `847130` | Laptops & portable PCs | CAP/CONS | 4,539 | **5,212** | 77.5% | 2,739 | -4.4% |
| **2 (3)** | `850440` | Electrical static converters / inverters | CAP | 982 | **1,440** | 60.8% | 1,042 | +51.6% |
| **3 (7)** | `850300` | Electric motor & generator parts | CAP | 405 | **1,210** | 84.0% | 787 | +107.1% |
| **4 (5)** | `847989` | Specialised industrial machines n.e.c. | CAP | 693 | **991** | 39.8% | 525 | +11.9% |
| **5 (10)** | `844630` | Shuttleless weaving looms (>30cm) | CAP | 302 | **811** | 75.2% | 370 | -12.9% |
| **6 (14)** | `844790` | Embroidery, lace & tufting machinery | CAP | 241 | **658** | 93.6% | 436 | +42.7% |
| **7 (2)** | `851762` | Telecom switching & routing gear | CAP | 1,144 | **557** | 14.1% | 296 | +25.4% |
| **8 (19)** | `848640` | Semiconductor/display assembly machines | CAP | 209 | **501** | 77.2% | 146 | -44.6% |
| **9 (4)** | `847150` | Servers & ADP processing units | CAP/CONS | 835 | **386** | 7.8% | 303 | +46.0% |
| **10 (12)** | `850450` | Electrical inductors | CAP | 254 | **350** | 59.9% | 228 | +34.7% |

Notice two quiet stories in the capital-goods table. First, India's textile cluster is modernising aggressively on Chinese hardware: shuttleless weaving looms (`844630`) nearly tripled (`$302M → $811M`) and embroidery/tufting machines (`844790`) reached **93.6% China+HK share** (`96.7%` in H1 FY27). Second, telecom switching gear (`851762`) fell from #2 to #7 (`$1,144M → $557M`, share down to `14.1%`) as India's trusted-telecom rules and 5G rollout shifted gear to European/Korean/ASEAN plants.

### Top 8 Consumer Goods (FY2025-26, China + HK)

| FY26 Rank (FY24) | HS6 | Product | Class | FY24 ($M) | FY26 ($M) | Share FY26 | H1 FY27 ($M) | H1 YoY |
|---:|---|---|---|---:|---:|---:|---:|---:|
| **1 (2)** | `852589` | Digital/CCTV/TV cameras | CONS | 697 | **778** | 39.4% | 296 | -32.6% |
| **2 (1)** | `851713` | Smartphones (finished) | CONS | 876 | **606** | 89.7% | 163 | -63.2% |
| **3 (3)** | `841480` | Air/vacuum pumps & compressors | CONS/INT | 417 | **576** | 46.7% | 126 | -56.7% |
| **4 (5)** | `852852` | Computer monitors | CONS/CAP | 362 | **387** | 59.5% | 198 | -1.2% |
| **5 (4)** | `851830` | Headphones & earphones | CONS | 382 | **325** | 53.2% | 139 | -33.3% |
| **6 (6)** | `380891` | Insecticides | CONS | 189 | **271** | 49.4% | 120 | -38.7% |
| **7 (83)** | `870380` | Battery electric vehicles (BEVs) | CONS/CAP | 17 | **244** | 65.8% | 261 | +138.5% |
| **8 (11)** | `380893` | Herbicides | CONS | 138 | **212** | 51.7% | 138 | +4.7% |

Look at rank #7: **Battery Electric Vehicles (`870380`)** jumped from rank 83 (`$17M` in FY24) to `$244M` in FY26 and **$261M in H1 FY27 alone** (China+HK share `84.1%` in H1 FY27), while **electric two-wheelers/cycles (`871160`)** jumped from `$1.6M` in H1 FY26 to **`$152.8M`** in H1 FY27 (`99.4%` share). Meanwhile, finished smartphones (`851713`) are vanishing — down to `$163M` in H1 FY27 (`-63.2%` YoY) because India now assembles them domestically using the `$8.17B` of `851779` phone parts in Table 2A.

---

## 5. Five Sector Spotlights (Plus the $10 Billion Hong Kong Bullion Box)

Aggregate tables tell you *what*; sector scorecards tell you *why*. Figure 5 puts India's ten largest import blocks side by side — FY24 vs FY26 value, H1 FY27 YoY growth, and market-share concentration.

![Sector Spotlights FY24, FY26 and H1 FY27](../figures/05_sector_spotlights_fy24_fy26_h1fy27.png)

### Spotlight 1: Electronics & ICT Supply Chain ($48.9B in FY26; H1 FY27 +41.3% YoY)

Electronics is now the single engine driving the bilateral balance. China+HK exports to India in our electronics & ICT stack rose **+39.1%** from FY24 (`$35.2B`) to FY26 (`$48.9B`), and then accelerated **+41.3% YoY** in H1 FY27 to **$34.0 billion** in six months — maintaining a **50.4%–52.9%** share of India's total electronics imports.

This is the direct flip side of India's smartphone and electronics export boom (which I tracked in a recent post on India's high-tech exports). Look inside the stack:

- **Phone & telecom parts (`851779`)** doubled from `$5.66B` (FY24) to `$11.80B` (FY26) and hit `$8.17B` in H1 FY27 (`+71.7%` YoY; China+HK share `89.2%`).
- **Integrated circuits (`854231`/`32`/`39`)** hit `$13.79B` in FY26 and `$12.37B` in H1 FY27 alone — led by memory chips (`854232`, `+224.6%` YoY) and processors (`854231`, `+37.6%` YoY).
- **Display modules (`852491` LCD + `852412`/`92` OLED)** hit `$3.64B` in FY26 (`94.4%` China+HK share in LCDs, `80.7%` in bare OLEDs in H1 FY27).
- **The sharp divergence inside HS `8471`:** While **laptops (`847130`)** eased under the DGFT Import Management System (`83.3% → 77.5% → 71.0%`), **servers (`847150`)** told an entirely different story. India's AI and data-centre server imports exploded in H1 FY27 — led by **Taiwan ($2.68B in six months, up from $73M in FY24)**, Singapore (`$1.08B`), the US (`$1.06B`), Mexico (`$1.05B`), and Hungary (`$933M`). China+HK's share of `847150` fell to just **3.7%**.

New Delhi clearly sees the component bottleneck: in April 2025 MeitY launched the **Electronics Components Manufacturing Scheme (ECMS)** with ₹22,919 crore, hiked it to **₹40,000 crore** in Budget 2026-27, and had approved 106 projects (₹69,548 crore in investment) by August 2026. But factories take 24–36 months to commission. Until they do, every extra billion dollars of Indian electronics assembly pulls in Chinese PCBs, displays, and camera modules.

**What HS8 quantity & price data reveals inside Electronics:**
- **India *is* localising PCBAs — the real `851779` surge is higher-value sub-assemblies.** Splitting `851779` at 8 digits shows populated circuit boards (`85177910`) are tiny (`$252M` in H1 FY27) and **fell `-27.2%` in physical volume**. Almost 97% of the line sits in `85177990` (other phone sub-assemblies — camera modules, enclosures, integrated modules, `$7.91B` in H1 FY27), where physical unit count barely rose (`+1.7%` YoY) while average unit value jumped **`+73.6%`** (`$0.96 → $1.66/unit`) as Indian factories moved into higher-spec flagship models.
- **Memory chips (`85423200`) are a global price shock, not a 3× volume flood.** Physical unit imports rose only **`+11.6%` YoY** in H1 FY27, while average landed price nearly **tripled (`+191.0%`, from `$9.70` to `$28.23/unit`)** amid the global AI DRAM/HBM supply squeeze.
- **Laptops (`84713010`) actually dropped `-31.3%` in units under IMS.** Dollar value looked almost flat (`$2.65B → $2.51B`) only because average landed laptop price jumped **`+38.1%`** (`$515 → $711/unit`, higher-spec machines). Meanwhile, **smartphone OLED panels (`85241220`, `$0.22M` FY24 → `$1.16B` FY26; `85249220`, `$520M` H1 FY27, `+129%` qty)** accounted for virtually all of India's bare OLED surge.

---

### Spotlight 2: Lithium-Ion Batteries ($4.8B in HS 8507; 86%–91% China+HK Share)

If electronics is the biggest dollar block, **lithium-ion batteries (`850760`)** are the purest strategic choke point. Imports from China+HK rose from `$2.50B` (FY24) to **`$4.28B` (FY26, 91.2% share)** and surged another **+79.5% YoY** in H1 FY27 to **`$3.37B`** in six months (`88.9%` share — over `$700M` in September 2026 alone).

India's EV two-wheeler/car rollout, telecom tower backups, and grid-scale Battery Energy Storage Systems (BESS) are scaling fast — while India's ACC Battery PLI gigafactories are still ramping up. Budget 2025-26 waived Basic Customs Duty on 35 EV battery capital goods and 28 mobile-battery capital goods, and Budget 2026-27 extended nil-BCD machinery waivers to BESS cell lines. That is sensible industrial plumbing — you can't build gigafactories while taxing the machinery to build them — but in the interim, India is importing nearly 9 out of every 10 lithium-ion dollars from China at the exact moment Beijing demonstrated (via MOFCOM's October 2025 battery/graphite export-control rules) that it views the battery supply chain as geopolitical leverage.

**What HS8 quantity & price data reveals:** India's ITC-HS has a single 8-digit code (`85076000`, measured in `NOS`). Contrary to the casual assumption that falling cell prices would show up as falling HS8 unit values, China+HK's average landed price per unit **rose `+49.5%` YoY** in H1 FY27 (`$2.59` FY24 → `$3.14` H1 FY26 → **`$4.70/unit`** H1 FY27) on `+20.1%` unit volume — because India's import mix is shifting rapidly from small low-cost smartphone cells into large EV prismatic cells and grid-scale BESS modules. Meanwhile, downstream **battery parts (`85079090`, `$376M` FY26)** *did* see a classic price drop (`-35.7%`, `$34.63 → $22.28/kg`) on `+188%` volume.

---

### Spotlight 3: Solar PV — Where ALMM Bit Hard, and Where ASEAN Caught the Rest

Solar is the single most instructive case study in the entire dataset. Back in 2024, India had imposed Basic Customs Duty (40% on modules, 25% on cells — later restructured in Budget 2025-26 to 20% BCD + 20% AIDC on modules and 20% BCD + 7.5% AIDC on cells) and **ALMM List-I** for modules. That killed finished Chinese module imports (`854143` fell from `$3.06B` in FY24 to `$529M` in FY26 and `$78M` in H1 FY27), but shifted demand upstream into **Chinese solar cells (`854142`)**, which climbed to `$1.90B` in FY26.

Then MNRE enforced **ALMM List-II for solar PV cells on June 1, 2026**, with no blanket extension. Watch the monthly DGCI&S numbers for China+HK imports of `854142` in Apr–Sep 2026:

| Month (2026) | Apr | May | **Jun (ALMM List-II)** | Jul | Aug | Sep | H1 FY27 Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| **China+HK `854142` ($M)** | 155.3 | 103.2 | **46.0** | **7.1** | **4.4** | **6.4** | **322.3** *(-67.2% YoY)* |
| **ASEAN-5 `854142` ($M)** | 284.4 | 227.2 | 187.7 | 114.4 | 107.4 | 146.5 | **1,067.6** *(65.2% share)* |
| **World Total `854142` ($M)** | 497.3 | 403.4 | 265.4 | 147.1 | 141.7 | 182.7 | **1,637.6** |

Look at that table twice:
- **Direct Chinese cell imports fell off a 97% cliff** — from `$155M` in April (and `$161M–$206M/month` in Jul–Sep 2025) to **`$4M–$7M/month`** in Jul–Sep 2026 (physical cell volume down **`-80.6%` YoY**). Even total world imports fell by two-thirds after June, showing ALMM genuinely forced module makers onto domestic cells.
- **AND look at who supplied the remaining imported cells in H1 FY27:** **Indonesia (`$726M`, `$0.505/cell`)**, **Thailand (`$262M`, `$0.499/cell`)**, and **Laos (`$173M`, `$0.551/cell`, up from `$64M` in all of FY26)** — all priced right on top of China's `$0.518/cell`! Those are Chinese-invested solar cell hubs built precisely to route around US and Indian tariffs.
- **HS8 unit-value forensics on solar inputs & wafers (Figure 12):**
  - **Solar Aluminium Frames (`76109030`):** China's H1 FY27 CIF price is **`$3,721/MT`**. Add India's September 2024 anti-dumping duty of **`$577/MT`** and China's duty-paid landed price is **`$4,298/MT`**. Malaysia's H1 FY27 CIF price (`$70M`, ADD-free) is **`$4,307/MT`** — literally within **$9/MT** of China's duty-paid price! That is textbook tariff-arbitrage pricing.
  - **Tempered Solar Glass (`70071900`):** After India hit China and Vietnam with ADDs, **Malaysia (`$246M` at `$2.50/SQM`)** and **Indonesia (`$0 → $62M` at `$2.35/SQM`)** stepped in right at China's **`$2.42/SQM`** factory price (and below ADD-hit Vietnam's `$2.77/SQM`).
  - **The next upstream squeeze — Undiffused Silicon Wafers (`38180010`, 98.3% China share):** As ALMM List-II forced Indian cell plants to ramp up, wafer imports surged **`+236.2%` in volume** in H1 FY27 (`$258M`) while China's landed price crashed **`-52.8%` YoY** to **`$6.39/kg`** — a **78% cumulative price collapse from FY24 (`$29.47/kg`)**. No wonder MNRE announced **ALMM List-III for wafers** in December 2026.

![Solar Supply-Chain HS8 Forensics](../figures/12_hs8_solar_arbitrage_prices.png)

---

### Spotlight 4: Pharma APIs — Bulk Drugs PLI Meets the Penicillin MIP

India's pharma API & organic-intermediate imports from China+HK dropped **-27.5%** between FY24 (`$7.24B`) and FY26 (`$5.25B`) and stayed flat in H1 FY27 (`$2.66B`, `-0.4%` YoY), though China+HK's market share remains stubbornly high at **75.2%**.

What changed in 2026 is the textbook interaction between industrial policy and trade defence. Under the ₹6,940 crore **Bulk Drugs PLI scheme**, 18 critical APIs had started commercial production in India by March 2026 — including **Penicillin-G** (Aurobindo's Kakinada fermentation plant), **6-APA**, and **Clavulanic Acid**. Almost on cue, Chinese suppliers slashed export prices to defend market share. Rather than wait two years for a standard anti-dumping cycle, DGFT issued **Notification No. 56/2025-26 on January 29, 2026**, slapping a one-year **Minimum Import Price (MIP)** on Penicillin G-potassium (₹2,216/kg, `29411010`), Amoxicillin Trihydrate (₹2,733/kg, `29411030`), and 6-APA (₹3,405/kg, `29411050`) for domestic-market imports (exempting EOUs/SEZs/Advance Authorisations so export formulations stayed competitive).

**What HS8 monthly prices prove (Figure 11, Panel A):**
- **The predatory price cut was real — and unmistakable.** In FY24, China sold Penicillin-G (`29411010`) to India at **`$32.79/kg`**. Between June and September 2025 — right as domestic PLI capacity commissioned — Chinese suppliers slashed the price in half, from `$29.27/kg` to **`$14.22/kg`** (bottoming at `$12.99/kg` in April 2026).
- **The MIP broke the dump cleanly with zero ASEAN rerouting and zero tariff-line spillover.** Penicillin-G (`29411010`) physical volume collapsed **`-69.9%` YoY** (`$57.3M → $13.9M`), and by **September 2026** China's landed price snapped straight back to **`$25.26/kg`** — literally touching the `₹2,216/kg` (`~$25.2/kg`) MIP floor!
- **The export carve-out worked as designed.** For **6-APA (`29411050`)**, volume dropped **`-37.8%` YoY** (`$143.1M → $71.0M`), while remaining cargoes continued landing at **`$23–$24/kg`** (below the `~$38.7/kg` floor) — showing that remaining imports are entering via the EOU/SEZ/Advance Authorisation export channel, while domestic-market dumping stopped. Meanwhile, the non-MIP control line (`29411090`, other penicillins) stayed flat (`+2.7%` qty), ruling out HS8 misclassification.

---

### Spotlight 5: Steel Safeguards, Vietnam ADD, and the Great BIS QCO Reversal in Petrochemicals

Two opposite experiments ran side by side in basic materials over the past 18 months — and HS8 unit-value data solves the exact puzzle behind both (Figure 11, Panels B and C):

1. **Flat Steel (`7208`–`7212`, `7225`–`7226`) — Closing the Vietnam loop, then watching China split across CBIC's CIF floors.** In April 2025, India imposed a 3-year tapering **Safeguard Duty** (12% → 11.5% → 11% below CIF floors of `$675–$964/MT`, explicitly excluding China from developing-country exemptions), followed in November 2025 by a **$121.55/MT anti-dumping duty on Hot-Rolled Coils from Vietnam** (`32/2025-Customs`). That double lock **crushed ASEAN steel rerouting**: ASEAN-5's share collapsed from **8.2%** (FY24) to **1.5%** (H1 FY27). Yet China+HK flat steel imports *rebounded* **+32.9% YoY** in H1 FY27 (`$518M → $688M`). HS8 unit values show *exactly* how:
   - **Breaking right through the 11.5% duty in thick HR coils:** `72083690` (HR coils >10mm) exploded `+4,250%` in tonnage (`$3.2M → $173.0M`) at **`$590/MT`** — well *below* CBIC's `$675/MT` floor! Chinese mills are paying the 11.5% safeguard duty (`+$68/MT`, landed `~$658/MT`) and still clearing Indian prices.
   - **Legally clearing *above* the CIF floor in HR plates & alloy plates:** `72085110` (`$74.5M`, `+128%` qty, **`$749/MT`**), `72085120` (`$34.4M`, **`$701/MT`**), and alloy HR plates `72254019` (`$53.3M`, `+1,838%` qty, **`$832/MT`**) all landed cleanly *above* the `$695/MT` HR-plate floor, entering **safeguard-exempt**. Meanwhile, colour-coated steel (`72107000`, `$964/MT` floor) collapsed **`-71.2%`** in volume (`$209M` FY24 → `$12.1M` H1 FY27), and safeguard-exempt **CRGO electrical steel (`72251100`, `$123M`)** saw China cut price `-30.6%` (`$2,396 → $1,662/MT`).
2. **Petrochemicals (`29025000` Styrene, `29173600` PTA, `39021000` Polypropylene) — A huge empirical surprise after the BIS QCO repeal.** Between July and November 2025, DCPC rescinded **32 mandatory BIS Quality Control Orders** — including Styrene on **October 27, 2025** and 14 petrochemical/fibre raw materials (incl. PTA & polymers) on **November 12, 2025** — after downstream MSMEs complained of feedstock shortages. The volume surge was instantaneous:
   - **Styrene (`29025000`)** jumped from **`$0.006M`** (H1 FY26) to **`$496.3M`** (H1 FY27, `64.4%` China share).
   - **PTA (`29173600`)** jumped **+439% YoY** (`$74.9M → $403.8M`, `58.0%` China share).
   - **Polypropylene (`39021000`)** jumped **+251% YoY** (`$104.3M → $366.2M`).

   **Here is what HS8 cross-country pricing refutes:** Anyone crying "below-market Chinese petrochemical dumping!" is wrong on the numbers. In H1 FY27, Chinese **Styrene landed at `$1,405/MT`** — *higher* than South Korea (`$1,320/MT`), Singapore (`$1,245/MT`), Taiwan (`$1,229/MT`), and Malaysia (`$1,161/MT`). Chinese **PTA landed at `$870/MT`** — *above* South Korea (`$788/MT`), Malaysia (`$823/MT`), Thailand (`$838/MT`), and Taiwan (`$854/MT`). And Chinese **Polypropylene (`$1,284/MT`)** sat squarely on ASEAN-5's average (`$1,282/MT`). China didn't capture 60% of India's post-QCO monomer market by undercutting regional benchmarks — it captured it at **market-clearing prices** simply because China is the only producer in Asia sitting on massive spot-ready merchant capacity.

![Forensic HS8 Policy Tests](../figures/11_hs8_trade_remedy_price_tests.png)

---

> ### Box: Separating Hong Kong's $10 Billion Bullion & Diamond Trade
>
> In FY2025-26, **Chapter 71** (precious metals and stones) from China+HK hit **$10.51 billion** — of which **$10.01 billion (95.2%)** was consigned from **Hong Kong** alone: `$3.12B` semi-manufactured silver (`710692`), `$2.77B` unwrought gold (`710812`), and `$2.67B` worked diamonds (`710239`). That single chapter accounted for **41.1%** of all Hong Kong imports in FY26 and inflated FY26's headline YoY jump by `+$3.56B` (before cooling `-22.4%` YoY in H1 FY27 as silver and gold flows normalised).
>
> Because Chapter 71 is classified as industrial/intermediate input under UN BEC5 (gold and silver feed India's jewellery fabrication trade), it sits inside the blue bar in Figure 2. Does it bias our conclusions? **No.** Strip out Chapter 71 completely and China+HK FY26 imports are still **$145.44 billion** (`72.7%` INT / `21.6%` CAP / `5.8%` CONS), and H1 FY27 imports are **$89.52 billion** (`+27.3%` YoY — *faster* growth than the headline, with `76.0%` INT and `4.8%` CONS).

---

## 6. The H1 FY27 Surge List — And What HS8 Volume vs. Price Separates

In the 2024 post, the surge list was dominated by solar modules, phone parts, and telecom gear. In H1 FY27 (Apr–Sep 2026 vs Apr–Sep 2025), the dollar surge is overwhelmingly **chips, phone assemblies, batteries, and post-QCO petrochemicals**:

![Top 12 Surging Imports in H1 FY27](../figures/06_top_surges_h1_fy27.png)

Ten of the top twelve surging items are **intermediates**, two are **capital goods** (`850300` electric motor/generator parts `+$407M`, and `850440` static converters/inverters `+$354M`), and **zero are consumer goods**. Just four HS6 lines — Memory ICs (`+$3.69B`), Phone parts (`+$3.41B`), Lithium-ion batteries (`+$1.49B`), and Processors (`+$1.33B`) — added **$9.93 billion** in six months (`54.5%` of the entire `$18.22B` H1 FY27 jump).

**But dollar surges alone can mislead — Figure 10 decomposes our Stage 2 HS8 data into physical volume vs. landed unit price:**

![HS8 Volume vs Price Decomposition](../figures/10_hs8_volume_vs_price_decomposition.png)

Scanning all **10,757 HS8 lines** across China+HK (uniform units, `≥$40M` in H1 FY27 or `≥$100M` in FY26) cleanly separates three very different stories:

1. **Global price/mix inflation (not dumping):** Memory ICs (`+12%` qty, **`+191%` price**), Phone parts ex-PCBA (`+2%` qty, **`+74%` price**), and Lithium-ion batteries (`+20%` qty, **`+49%` price** as EV/BESS modules overtake small cells).
2. **Policy-driven physical contractions:** Solar PV cells (`-81%` qty), Penicillin-G (`-70%` qty), 6-APA (`-38%` qty), Laptops (`-31%` qty), and Populated PCBs (`-27%` qty).
3. **Genuine volume-surge + price-crash lines (the real overcapacity watchlist — 41 HS8 lines in H1 FY27, 57 in FY24→FY26):**
   - **Battery electric cars (`87038030`, `$261M` H1 FY27):** Volume **`+425%`** (`5,483 → 28,818` cars/kits), landed price **`-54.6%`** (`$19,917 → $9,050/unit`).
   - **Electric scooters (`87116020`, `$144M` H1 FY27):** Volume **`+25,638%`**, landed price **`-45.5%`** (`$277 → $151/unit` — classic SKD/CKD kit surge), alongside electric semi-trailer road tractors (`87012400`, `$114M`, `+785%` qty, `-16.8%` price).
   - **Undiffused silicon wafers (`38180010`, `$258M` H1 FY27):** Volume **`+236%`**, price **`-52.8%`** (`$13.54 → $6.39/kg`, down `-78%` from FY24).
   - **Embroidery machines (`84479020`, `$423M` H1 FY27):** Volume **`+200%`**, price **`-51.3%`** (`$2,845 → $1,385/unit`).
   - **Permanent / rare-earth magnets (`85051190`, `$76M` H1 FY27):** Volume **`+114%`**, price **`-43.8%`** (`$6.19 → $3.48/kg`).
   - **FY24→FY26 chemical & industrial overcapacity staples:** Suspension-grade PVC resin (`39041020`, `$736M` FY26, `+59%` qty, `-20.4%` price to `$650/MT`), lab-grown diamonds (`71042120`, `$593M`, `+74%` qty, `-53.5%` price), combine harvesters (`84335100`, `$322M`, `+1,168%` qty, `-48.9%` price), acetic acid (`29152100`, `$309M`, `+74%` qty, `-23.0%` price), and aniline (`29214110`, `$290M`, `+394%` qty, `-25.2%` price, `95.7%` China share).

---

## 7. The Rerouting Check: Water Finding a Crack in the Wall

In my November 2025 post on US tariffs, I wrote that supply chains route around tariffs the same way water finds a crack in a wall. Does the exact same plumbing show up in India's China measures?

Figure 7 screens every HS6 product where India's imports from China+HK lost market share between FY24 and FY26 (moving right on the horizontal axis) while **ASEAN-5** gained market share (moving up on the vertical axis).

![ASEAN-5 Rerouting Check FY24 to FY26](../figures/07_asean_rerouting_fy24_to_fy26.png)

The top-right quadrant is unmistakable — and almost every large bubble sitting inside it maps straight onto a specific Indian trade barrier or China-plus-one supply chain:

- **Solar inputs (pure tariff/ADD rerouting):** Tempered solar glass (`700719`: China+HK `-21.4 pp`, ASEAN-5 `+22.2 pp` by FY26; widening to `-40.5 pp` / `+41.0 pp` in H1 FY27), ethylene/EVA film (`392010`: China `-31.1 pp`, ASEAN-5 `+42.6 pp` via Thailand & Vietnam), and aluminium frames (`761699` & `761090`: China `-15` to `-24 pp`, ASEAN-5 `+22` to `+31 pp` via Vietnam & Malaysia).
- **Cold-rolled stainless steel (`721933`/`34`/`35`):** China+HK shares fell **25 to 56 percentage points** while ASEAN-5 (especially Vietnam, Malaysia, Indonesia) jumped **21 to 48 percentage points** — which is precisely why DGTR initiated a fresh stainless-steel cold-rolled probe in September 2025.
- **Solar PV cells (`854142`, in H1 FY27):** After ALMM List-II hit in June 2026, direct China+HK share dropped `-43.6 pp` while Indonesia, Thailand, and Laos stepped straight into the breach.
- **Not all ASEAN shifts are "fake" rerouting:** Solid-state drives (`852351`, Malaysia/Singapore `+18.9 pp`), semiconductor manufacturing machinery (`848620`, Malaysia/Singapore `+39.7 pp`), and printers/monitors (`844331`/`852852`, Thailand/Vietnam) reflect genuine multinational manufacturing hubs in Southeast Asia — though often still pulling Chinese sub-components upstream.

---

## 8. What the Government Has Done Since May 2024 — And What Actually Worked

Rather than grading policy by press releases, we logged **15 major trade and industrial measures** (May 2024–Dec 2026) with primary-source Gazette/DGTR/CBIC/MNRE/DGFT/DCPC notifications in [`docs/policy_measures_tracker.csv`](../docs/policy_measures_tracker.csv) and joined them directly to our HS6 trade data.

![Policy Scorecard HS6](../figures/08_policy_scorecard_hs6.png)

### Table 4 (Summary): Empirical Scorecard of India's 2024–26 Trade Measures (HS6)

| Measure (Effective Date) | HS Scope | China+HK FY24 ($M) | H1 FY27 ($M, YoY) | China+HK Share (FY24 → H1'27) | ASEAN-5 Share (FY24 → H1'27) | Empirical Verdict |
|---|---|---:|---:|---:|---:|---|
| **Solar ALMM List-II** *(Jun 2026)* | `854142/43` | 4,107 | 400 **(-67.6%)** | 66.2% → **22.6%** | 31.0% → **63.4%** | **Direct China hit; ASEAN/Laos absorbed rest** |
| **Penicillin / 6-APA / Amox MIP** *(Jan 2026)* | `294110` | 722 | 121 **(-50.2%)** | 92.5% → **81.0%** | 0.1% → **0.1%** | **Worked cleanly; zero rerouting** |
| **Solar Glass ADD (China+VN)** *(Dec 2024)* | `700719` | 304 | 373 **(-13.7%)** | 88.5% → **48.0%** | 10.3% → **51.3%** | **Malaysia (`$2.50/SQM`) & Indonesia (`$2.35`) matched China** |
| **Solar Alu Frames ADD (China)** *(Sep 2024)* | `761090/1699` | 438 | 341 **(-22.6%)** | 72.7% → **45.6%** | 6.2% → **38.9%** | **Malaysia (`$4,307/MT`) priced right at China + `$577` ADD** |
| **IT Hardware IMS** *(CY25–26)* | `847130–50` | 5,576 | 3,156 **(+0.3%)** | 68.6% → **25.7%** | 19.5% → **18.6%** | **Laptop units fell `-31%` (`84713010`); Taiwan servers boomed** |
| **Flat Steel 12% Safeguard + VN ADD** *(Apr/Nov 25)* | `7208–12/25–26` | 1,445 | 688 **(+32.9%)** | 23.2% → **26.2%** | 8.2% → **1.5%** | **Crushed VN; China beat duty in `72083690` (`$590/MT`) & cleared `$695` plate floor** |
| **BIS QCO Withdrawals (Styrene/PTA)** *(Oct–Nov 25)* | `290250` / `291736` | 90 / 2,219 | 595 **(+911%)** / 2,097 **(+90%)** | 6.3%→**59.1%** / 18.9%→**33.2%** | 21.4%→12.6% / 20.3%→24.0% | **Immediate volume flood — at market-clearing (not below-Korea) prices** |
| **Budget 2025-26 Cuts & ECMS** *(Feb/Apr 25)* | `8507/17/24/34` | 9,491 | 13,112 **(+54.8%)** | 59.0% → **88.7%** | 5.7% → **5.4%** | **PCBAs (`85177910`) fell `-27%` qty; flagship modules & EV cells scaled** |

Four practical lessons fall straight out of that scorecard:

1. **Country-agnostic procurement rules and price floors beat country-specific tariffs.** ALMM List-II (domestic-cell mandate) and DGFT's Penicillin MIP (global CIF floor) produced 50%–70% cuts within quarters, while single-country ADDs on solar glass and frames pushed 30–40 percentage points of market share straight into Malaysia and Indonesia — priced within `$9/MT` of China's duty-paid cost. When India *did* cover ASEAN explicitly (the Vietnam HRC ADD alongside the global steel safeguard), ASEAN rerouting collapsed from `8.2%` to `1.5%`.
2. **Separate real dumping from spare capacity before pulling the tariff lever.** HS8 prices prove Penicillin-G (`$32.8 → $14.2/kg`), silicon wafers (`$29.5 → $6.4/kg`), electric cars (`-55%`), and PVC resin (`-20%`) saw genuine price crashes. Post-QCO Styrene (`$1,405/MT`) and PTA (`$870/MT`) did *not* — China beat Korea and ASEAN on available spot tonnage, not predatory pricing. Treating both with the same blunt QCO hammer hurts downstream Indian MSMEs.
3. **Assembly PLIs deepen component dependence before they reduce it — and HS8 shows the transition is already starting.** Smartphone assembly is a genuine export success (`851713` finished imports fell `-63%`), and populated PCBs (`85177910`) already dropped `-27%` in physical units. The `$7.9B` surge in `85177990` is higher-value flagship modules (`+74%` unit value on `+1.7%` qty) — the unavoidable J-curve of industrial catch-up, *provided* ECMS delivers domestic displays, camera modules, and battery cells over FY27–FY29.
4. **Speed matters.** Notice that DGTR's recommended 23%–30% ADD on Chinese solar cells (`AD(OI)-24/2024`, final findings Sep 2025) was still awaiting Finance Ministry notification a year later, while ALMM List-II had already cut Chinese cell volumes by 81% administratively in June 2026.

---

## 9. The Global Backdrop: China's $1.19 Trillion Surplus and the Weaponisation of Supply

None of India's numbers happened in a vacuum. In my 2024 post, I pulled China's CY2022 major-partner table (when China's global trade surplus was `$877.7 billion`) and warned that US and EU barriers would push Chinese industrial overcapacity toward open developing markets.

Here is the updated picture from the **General Administration of Customs of China (GACC, January 14, 2026)** for **CY2025**:

![China Global Trade Surpluses CY2025 vs CY2022](../figures/09_china_global_partners_cy2025.png)

### Table 5: China's Top Trade Partners & Surpluses (CY2025, Official GACC, USD Billions)

| Partner | Total Trade 2025 | China Exports 2025 | China Imports 2025 | China Balance 2025 | China Balance 2022 | Change (2025 vs 2022) |
|---|---:|---:|---:|---:|---:|---:|
| **World Total** | **6,354.8** | **3,771.9** | **2,582.9** | **+$1,189.0B** | +$877.7B | **+$311.3B** |
| Hong Kong | 367.4 | 335.6 | 31.7 | +$303.9B | +$289.7B | +$14.2B |
| European Union | 828.1 | 559.9 | 268.2 | +$291.8B | +$276.6B | +$15.2B |
| United States | 559.7 | 420.1 | 139.7 | **+$280.4B** | +$404.4B | **-$124.0B** |
| ASEAN | 1,054.6 | 665.2 | 389.4 | **+$275.8B** | +$159.2B | **+$116.6B** |
| **India** | **155.6** | **135.9** | **19.7** | **+$116.1B** | **+$101.1B** | **+$15.0B** |
| Vietnam | 296.1 | 198.1 | 98.0 | +$100.2B | +$58.9B | +$41.3B |
| Netherlands | 114.3 | 93.8 | 20.5 | +$73.4B | +$105.2B | -$31.8B |
| United Kingdom | 103.7 | 85.1 | 18.6 | +$66.4B | +$59.7B | +$6.7B |
| Japan / Korea / Taiwan | 967.7 | 385.1 | 582.5 | -$277.9B | — | *(China's upstream deficit)* |

Read that table like a balance sheet:

- Despite the steepest US tariff wall in nearly a century, China's global trade surplus did not shrink — it jumped by **$311 billion** to an unprecedented **$1.189 trillion** in CY2025.
- **The US surplus dropped by $124 billion (`$404.4B → $280.4B`), and ASEAN alone absorbed $116.6 billion of that displacement** (Vietnam `+$41.3B`), while the EU (`+$15.2B`) and **India (`+$15.0B` in CY2025, accelerating sharply into 2026)** absorbed much of the rest.
- **India is now China's second-largest single-country trade surplus in the world (excluding Hong Kong)** — behind only the United States, and ahead of Vietnam (`$100.2B`), the Netherlands (`$73.4B`), and the UK (`$66.4B`). And that is on *China-only* GACC data (`$116.1B`); add Hong Kong and India's FY26 bilateral deficit is `$128.4B`.

And there is one genuinely new risk that was still theoretical in May 2024: **Beijing is now actively weaponising upstream export controls.** In April 2025, MOFCOM imposed export licensing on seven medium and heavy rare-earth elements and permanent magnets (`2846`/`850511`, where China+HK supplies **77%–81%** of India's imports), immediately rattling Indian EV and auto-component lines; in October 2025, it expanded controls to extraterritorial rare earths, select lithium-ion battery technologies, and graphite anodes (partially suspended for one year in November 2025). When a single country holds 80%–95% of your battery cells, rare-earth magnets, silicon wafers, LCD/OLED glass, and antibiotic precursors — and shows it will pull the export-license lever during geopolitical friction — "buying from the cheapest supplier" ceases to be purely an efficiency question.

---

## 10. So What? Five Practical Takeaways

Checking my May 2024 recommendations against two years of HS6 and HS8 evidence:

1. **Stop treating the headline deficit number as the target — manage the ≥80% concentration tail and track physical quantities, not just dollars.** A `$156 billion` import bill where 95% is industrial inputs and capital goods is not inherently a crisis — especially when `$3.7B` of H1 FY27's jump was a 3× global memory-chip price spike and laptop unit imports actually fell 31%. What *is* a crisis is having **769 HS6 products above 80% single-country dependence** — led by silicon wafers (`98%`), displays (`91%`), lithium-ion batteries (`89%`), phone sub-assemblies (`89%`), and rare-earth magnets (`77%`).
2. **Design trade remedies for ASEAN tariff arbitrage from day one.** Single-country ADDs against China alone are now a game of whack-a-mole where Malaysia, Indonesia, Thailand, Vietnam, and Laos price within dollars of China's duty-paid cost. Where genuine predatory pricing threatens strategic domestic capacity (like Penicillin-G or solar cells/wafers), pair **global or regional scope** (like the steel safeguard + Vietnam HRC ADD) or **targeted domestic-content / MIP floors with clean export carve-outs** (like ALMM List-II and DGFT Notif. `56/2025-26`) — and tighten Rules of Origin audits under AITIGA.
3. **Never confuse capacity bottlenecks with below-market dumping — and calibrate QCOs accordingly.** Lifting the Styrene and PTA QCOs relieved downstream MSMEs without causing below-market dumping (China priced at or above Korea and ASEAN). Save trade-defence instruments for the real HS8 price-crash lines: silicon wafers, EVs/e-scooter SKD kits, PVC suspension resin, aniline, and predatory API cuts.
4. **Stay the course on the Electronics J-curve — and grade ECMS on HS8 component share.** PCBAs (`85177910`) are already shrinking in volume (`-27%`). The right KPI for MeitY's ₹40,000 crore ECMS over FY27–FY29 is whether China+HK's share of `85177990` (phone sub-assemblies), `853400` (PCBs), and `852491/12` (displays) starts bending down from 75%–94% the way laptops (`84713010`) bent down from 87% to 71%.
5. **Re-engage selectively on Chinese capital & JV technology where India has zero domestic base.** Blocking equity JVs in cells, wafers, displays, and specialty machinery while importing `$31 billion` of Chinese machines and `$116 billion` of Chinese intermediates leaves India with all the supply-chain risk and none of the domestic capability. Managed minority JVs with mandatory technology transfer and localisation milestones are strictly better than 90% import dependence.

---

### Data, Code & Reproducibility

All cleaned datasets (Parquet & CSV), UNSD HS2022 → BEC Rev. 5 concordance tables, primary-source policy tracker, GACC CY2025 dataset, Stage 1 & Stage 2 audit logs, Python scripts, and all 12 high-resolution (300 dpi) figures are open-sourced in the GitHub repository:

- **Repository:** [github.com/Tiru-Kaggundi/Imports_from_China](https://github.com/Tiru-Kaggundi/Imports_from_China)
- **Raw sources:** Directorate General of Commercial Intelligence and Statistics (DGCI&S), Ministry of Commerce & Industry — India's merchandise imports (by Country of Consignment) and exports (by Country of Destination) at **HS6** (all 236 import / 244 export partners) and **HS8 with Quantity & Unit** (11 key Asian suppliers + USA yearly, 10,757 tariff lines, reconciling to `$0.00` against HS6 across all 36 spotlight lines), FY2022-23 through FY2025-26 plus monthly April–September 2025 and April–September 2026.
- **End-use classification:** Official UNSD HS2022 → UN BEC Rev. 5 correlation tables (99.9999% China+HK coverage), preserving the 2024 dual-use hybrid hierarchy (`851713` smartphones = Consumer).
