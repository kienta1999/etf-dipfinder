> Run by: Muse Spark (muse-spark) — full panel

# Verifier — RUN 2026-12-04 (etf-dip-pick, full panel)

Scope: every fund the rule buckets **buy** this run — XSD, XAR, AIQ, NLR, GLD, PICK, AMLP, UFO — re-checked
against primary sources via web search and page-text fetch on 2026-12-04 (no live browser used). **There are NO core
rows this run** (scores.csv has zero rows with `bucket == core`); the core-bucket check was considered and there is
nothing to verify under it. All 8 buys have `stabilizing == True`, `veto == False`, `thin == False`,
`theme_rank == 1`, and cause ≥ 7, so each satisfies the buy gate on the rule's own numbers.

**Demotions: NONE.** No buy's load-bearing fact failed. Flags below are stale or imprecise figures — three in the
favorable direction (WSTS, UFO 1-year return, Brent is a $3 imprecision) and two that cut mildly the other way
(NLR top-10 concentration now higher; IEA 2026 oil demand lower than the ballot's figure) — none overturns a
load-bearing claim. Dossier section-D items that are not load-bearing for these 8 buys were not individually
re-checked this run; they carry forward from prior verifiers' ledger rows.

## Regime premises

| Claim | Verdict | Evidence |
|---|---|---|
| FOMC meets Dec 8–9, 2026 (SEP meeting); decision Dec 9, 2 p.m. ET | Confirmed | federalreserve.gov `fomccalendars.htm` fetched 2026-12-04: "December 8–9*", SEP meeting; Last Update Nov 18, 2026. Decision 2 p.m. ET is the standard statement time. |
| Dec 3 pricing: ~94–96% for a 25bp HIKE | Confirmed | Dec 3 snapshots range ~91.5–96.1% 25bp (Barron's/CME via CNBC Dec 3: ~91.5%; FXStreet 91.8%; fed-funds futures 95.7%; growbeansprout 96.1%; Dec 1 snapshot 94.1%). Dossier's range sits inside the Dec 1–3 range. 50bp tail ~8.5% (FXStreet 8.2%, Reuters 9%); hold ~0–2%. It is a HIKE, not a cut. |
| 10-year Treasury above 5% | Confirmed | Dec 3, 2026 close 5.075–5.08% (Morningstar/Tradeweb; Treasury via FactIQ 5.08%), up from 5.07% Dec 2 and 4.93% Nov 30. |
| Oil Dec 3: WTI ~$84 / Brent ~$90 | Confirmed — Brent imprecise | WTI settled **$84.36** (−3.02%) ✓. Brent settled **$92.94** (−2.51%) — ~$3 above the dossier's ~$90. Drop/glut direction correct: EIA crude build +3.288M bbl (week ended Nov 27), record US production 14.088M bpd, SPR 270.5M bbl (lowest since Aug 1982). |
| Nasdaq: worst November since 2008 | Confirmed | Composite −3.77% in November to 24,479.21 (Nov 30 close); Nasdaq-100 −4.65%; S&P 500 −3.1%; second straight monthly loss; Nasdaq still >10% below its Oct 6 record (correction). (Reuters/CNBC/TheStreet, Nov 30–Dec 1.) |
| BTC crashed Dec 3 to ~$51k on a US encryption/quantum warning; $2.56B liquidations in 24h | Confirmed | BTC briefly below $51,000 on Dec 3 (lowest since Aug 2024), ~−11% on the day; CoinGlass >$2.56B crypto liquidations in 24h. Trigger: NSA Dec 2 statement urging faster transition to post-quantum cryptography, plus a joint statement with 8 tech companies, after Anthropic's Nov 30 lattice-cryptography papers. No evidence Bitcoin's cryptography has been compromised. |
| Spot gold Dec 3 ~$3,646 | Confirmed | Spot gold $3,645.29 at 16:20 GMT Dec 3 (+1.1%, Reuters); Dec gold futures $3,644. |
| Spot silver Dec 3 ~$44 | Confirmed | Silver $44.21 (+2.5%) Dec 3 (Reuters). The dossier's parenthetical "65% off Jan $125 high" was **not** independently re-verified this run. |
| DXY Dec 3 | Confirmed | Close ~105.04–105.05 (+0.19–0.20%), intraday high 105.10, a 21-month high, sixth straight day of gains (Reuters/Globicus-Yahoo Finance). Ledger already had Nov 19 close 103.90. |
| FY27 CR (P.L. 119-103) expires Dec 11, 2026 | Confirmed — still live | Funded through Friday Dec 11, 2026 (P.L. 119-103 Div. A sec. 106(3)); as of Dec 4, 0 of 12 FY27 bills are law (House 3 passed, Senate 0); no new CR text enacted. OMB's Nov 23 anomalies list for a stopgap through Mar 31 is planning, not law. |

## XSD — semis (cause 7 / necessity 10 / catalyst 7 / basket 10 / price 9) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 47 holdings, modified equal-weight, top-10 ~32–34%, 0.35% fee | Confirmed | SSGA Dec 2, 2026: 47 holdings, 0.35% gross expense ratio, modified equal-weight index; top-10 32.47% (stockanalysis). Matches the ballot exactly. |
| Necessity: WSTS "~$975B (+25%)" | Confirmed — flag: figure stale, favorable direction | "~$975B" is the **Autumn 2025** forecast. WSTS **Autumn 2026** forecast, released Dec 1, 2026: 2026 market **$1.8T (+126.6% vs 2025's $795.6B)**, memory **$1.02T (+345%, first year above $1T)**, 2027 **$2.6T (+44.1%)**. The demand-growth case is far stronger than the ballot's number; necessity 10 is not undermined. New ledger row `semis/WSTS-Autumn26`. |
| Catalyst: Micron fiscal Q1 2027 results Dec 17, 2026; guided $61.5B; >75% of memory output committed | Confirmed | Micron notice Nov 19, 2026 (GlobeNewswire): results Thu Dec 17, 2026 after close, call 2:30 p.m. MT / 4:30 p.m. ET; guided revenue $61.5B ±$1.5B, adj EPS $38.15, gross margin ~86.25%. ">75% of 2027 output committed": FQ4 call Sep 30, 2026 and CEO Mehrotra at TomorrowX Summit Nov 18, 2026 ("75% of 2027 supply already sold out"). Nuance: volume is committed; prices sit in bands and reset annually. 26 SCAs, $32B customer deposits/commitments, >35% of revenue through 2030. |
| Catalyst: Broadcom Q4/FY2026 results Dec 9, 2026; guided ~$34.8B incl. $21.7B AI semis | Confirmed | Broadcom announcement Nov 9, 2026 (PR Newswire): results Wed Dec 9, 2026 after close, call 2:00 p.m. PT / 5:00 p.m. ET; guided revenue ~$34.8B (+93% y/y), AI semiconductor revenue $21.7B (+236% y/y), non-GAAP operating margin ~66%. |
| Catalyst: CES 2027 Jan 6–9; AMD presentation Jan 5, 10:00 a.m. PT | Confirmed | CTA: show floor Wed Jan 6–Sat Jan 9, 2027 (LVCC/Venetian Expo); Media Days Jan 4–5. AMD launch event Tue Jan 5, 10:00 a.m. PT, Mandalay Bay, led by Jack Huynh (teaser Nov 17, 2026); no products named. |
| Context: DOJ subpoenaed Nvidia Dec 2, 2026 (witness, not target) | Confirmed | Bloomberg/Reuters/Yahoo Finance Dec 1–2, 2026: DOJ subpoenaed Nvidia as a witness in criminal chip-smuggling probes (alleged Supermicro diversion; Singapore cloud firm Megaspeed); no company charged; Nvidia: "We cooperate with all government requests." NVDA −3.00% to $151.72 Dec 2; Huang Senate Banking testimony Dec 3, 10 a.m. ET. |

## XAR — defense-us (cause 7 / necessity 8 / catalyst 7 / basket 10 / price 7) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: ~35–50 names, top-10 ~29–33%, 0.35% fee | Confirmed | SSGA fact sheet Sep 30, 2026: 50 holdings, 0.35% fee, modified equal-weight; top-10 ≈ 29.95% (sum of listed weights: Rocket Lab 3.33%, Moog 3.13%, Honeywell Aerospace 3.08%, AeroVironment 2.99%, Woodward/Howmet/Lockheed/Heico 2.93% each, Curtiss-Wright/TransDigm 2.90% each). |
| Cause/necessity: SIPRI world military spending $2,718B in 2024, +9.4% real, steepest rise since at least 1988 | Confirmed | SIPRI fact sheet, Apr 2025: $2,718B in 2024, +9.4% real, steepest rise since at least 1988 / end of the Cold War. Matches the ballot exactly. |
| Catalyst: Senate FY27 defense bill Nov 17, 2026, ~$1.072T vs $1.5T request | Confirmed | Ledger row `defense-us/defense-bill-Nov17` (Breaking Defense Nov 17, 2026; Defense News Nov 16, 2026): ~$1.1T ($1.072T DOD) vs $1.5T request ($1.15T base + $350B reconciliation); $47.2B munitions, $9.4B Golden Dome, $3B DAWG; bill still needs floor passage and House reconciliation. |
| Catalyst: FY27 CR expiry Dec 11, 2026 | Confirmed | See regime table — P.L. 119-103, still live, no new stopgap as of Dec 4. |

## AIQ — ai/robot (cause 7 / necessity 7 / catalyst 8 / basket 7 / price 9) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 88 holdings, top-10 ~33–35%, 0.68% fee | Confirmed | Global X fact sheet Oct 31, 2026: 88 holdings, 0.68% total expense ratio; top-10 ≈ 33.2% (Palantir 4.34%, Microsoft 3.98%, Tesla 3.64%, SpaceX 3.32%, Oracle 3.17%, Apple 3.12%, Amazon 2.99%, Meta 2.95%, Nvidia 2.85%, TSMC 2.84%). |
| Necessity: IDC AI infrastructure spending $521B in 2026 | Confirmed | IDC Worldwide Quarterly AI Infrastructure Tracker, Q2 2026 (release Oct 2026): full-year 2026 forecast **$521B**, raised from $497B, ~63% y/y (from $318.7B in 2025); $1.17T in 2029, $1.33T in 2030. |
| Catalyst: Tesla FSD EU decision Dec 15, 2026 | Confirmed — note: date yes, outcome not certain | European Commission draft agenda Nov 24, 2026 (120th TCMV, Comitology Register CMTD(2026)1974): item 4, Dec 15, 10:40–11:10 Brussels time, "further examination on draft Commission implementing decision authorising the Kingdom of the Netherlands to grant EU type-approval for the 'Tesla Assisted Driving' system (with possible vote)". EU-wide approval needs 15 of 27 states representing 65% of EU population. The vote is **possible, not guaranteed**, and the Commission said Nov 25 that all parties acknowledge modifications are still necessary. RDW provisional approval Apr 10, 2026, now recognized in 12 states. The ballot's "decision" framing overstates certainty; the date is right. New ledger row `ai/robot/Tesla-FSD-Dec15`. |
| Catalyst: China robot export controls effective Dec 29, 2026 | Confirmed | MOFCOM + General Administration of Customs Announcement No. 63 of 2026, issued Nov 30, 2026: dual-use export controls on legged robots, high-torque joint modules, robot software and technology, effective Dec 29, 2026. It is a **licensing regime, not a ban**; stand-alone non-combinable single-legged and bipedal robots are generally exempt. New ledger row `ai/robot/China-robots-Dec29`. |
| Catalyst: NVIDIA GTC 2027 Mar 14 | Not relied on — stays Disputed | Re-checked today: still split on nvidia.com itself — FAQ "March 14–18, 2027" vs homepage/call-for-submissions "March 15–18". Event, venue and month undisputed; only the start day. The catalyst ballot correctly does not rely on GTC. Disputed row re-verified in-cell. |

## NLR — nuclear (cause 8 / necessity 8 / catalyst 6 / basket 7 / price 7) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 0.52% fee; top-10 ~58–62% | Confirmed — flag: top-10 range stale, concentration now higher | VanEck profile Sep 2026: gross/net expense ratio 0.52% ✓. Top-10 61.1% per Jun 30, 2026 N-PORT (Cameco 8.41% largest) matches the ballot's range — but the current snapshot is **68.69%** (Schwab, Dec 2, 2026; PEG 10.5%, CEG 10.0%, Fortum 8.1%, Cameco 7.7%; DividendVision Dec 1: 68.4%). Concentration has risen since the Sep 30 N-PORT basis; it remains within the range the panel scored as 7 for SMH/SOXX, so no demotion — but the ballot's "~58–62%" is stale. |
| Cause: IEA record nuclear generation 2,701 TWh in 2025 | Confirmed | IEA Global Energy Review 2026: annual nuclear generation reached a record high (+1.2% in 2025). World Nuclear Association World Nuclear Outlook 2026: 2,701 TWh in 2025, up 35 TWh from 2024, ~9% of world electricity; capacity 420 GW, 78 GW under construction. |
| Cause: spot uranium ~$90/lb; long-term contract prices at record ~$99 | Confirmed | Spot $90.06/lb Dec 3, 2026 (Yellowcake Analytics, 10:53 a.m. ET); $89.40 Nov 27 close. TradeTech long-term indicator $99.00/lb Oct 31, 2026 — highest since the series began in 1996. Cameco month-end Oct 31: LT $98.00 / spot $91.55. |
| Catalyst: Cameco Q4/full-year 2026 results Feb 12, 2027 | Confirmed | Cameco Q3 2026 release Oct 30, 2026 (SEC 6-K ex-99.1): "We plan to announce our 2026 fourth quarter and annual consolidated financial and operating results before markets open on February 12, 2027. Announcement dates are subject to change." No competing date; aggregators label it estimated. |

## GLD — gold (cause 7 / necessity 6 / catalyst 6 / basket 10 / price 8) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: sole-asset gold bullion, 0.40% fee | Confirmed | State Street: 1 holding — gold bullion 100.0% (daily NAV file, Nov 27, 2026); expense ratio 0.40%; grantor trust, custodians HSBC/JPMorgan; ~$120B net assets; each share ~0.0917 oz (down from 0.10 oz at launch as the fee is paid by selling gold). |
| Necessity: WGC central-bank buying 863t in 2025, 16th straight year of net buying | Confirmed | World Gold Council Gold Demand Trends FY2025: central-bank purchases 863.3t in 2025 — below the 1,000t+ of the preceding three years, still well above the 2010–2021 average (473t); 16th straight year of net buying (2010–2025). Matches the ballot. |
| Price: spot gold Dec 3 ~$3,646 | Confirmed | See regime table — $3,645.29 at 16:20 GMT Dec 3. |

## PICK — base-metals (cause 7 / necessity 8 / catalyst 2 / basket 9 / price 9) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 242 holdings, top-10 ~48%, 0.39% fee, BHP 14.1% largest | Confirmed | Expense ratio 0.39% everywhere; top-10 48.42–48.97% (Robinhood Dec 1, 2026: 48.42%; stockanalysis 48.50%; TradingView 48.97%); BHP 14.08–14.26% largest. Holdings count varies by vendor/date (242 TradingView; 267 stockanalysis; 287 Robinhood) — the ballot's 242 matches TradingView's count. |
| Necessity: IEA copper demand +~7 Mt by 2040; supply ~25% short of primary requirements by 2035 | Confirmed | IEA Global Critical Minerals Outlook 2026 (Jul 16, 2026): copper demand +~7 Mt by 2040 (largest absolute increase of any critical mineral); supply from existing/announced projects ~25% short of primary requirements by 2035 (narrowed from ~30% in the prior Outlook). Matches the ballot exactly. |
| Catalyst 2: "nothing on the calendar" | Confirmed as scored — with a counter-note | No single dated copper catalyst event was found in 2027. Counter-note: ICSG Oct 14, 2026 forecast sees the refined-copper balance **loosening** in 2027 — surplus 368,000t (vs 104,000t in 2026), mine growth 3.1%, refined growth 3.4% vs usage +2.5% (UBS is the outlier, seeing a 379,000t deficit). That cuts against near-term tightness but does not touch the structural IEA demand case. Catalyst stays 2 — the panel already scored it 2, and the buy rests on `stabilizing == True`. No demotion. |

## AMLP — oil/gas (cause 8 / necessity 6 / catalyst 5 / basket 4 / price 9) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 1.01% total operating expenses; top-10 ~96–99%; C-corp | Confirmed | ETFdb fact sheet Sep 30, 2026: total operating expenses 1.01% (management 0.84% + income tax expense 0.17%). Top-10 96.32% (TradingView); N-PORT Aug 31, 2026 top-10 = 100.94% of net assets; only 15 holdings. Structure: C-Corporation. The ballot's 1.01% is total expenses incl. tax, not the 0.85% management fee alone. |
| Necessity: IEA oil demand ~104–105 Mb/d | Confirmed — flag: figure stale for 2026 | The ballot cites the Feb 2026 IEA OMR. IEA Oil Market Report Nov 13, 2026: 2026 demand **102.3 mb/d (−2.7 mb/d in 2026)**, rebounding to **104.3 mb/d in 2027**; supply 108.1 mb/d in 2027; Q4 2026 surplus +1.7 mb/d, 2027 surplus ~3.8 mb/d. The level is ~2 mb/d lower and demand contracted in 2026; the ballot's range is close to the 2027 rebound figure. The "no scalable substitute for jet fuel/petrochemicals" leg still holds, and necessity 6 was already the weakest necessity among the buys. No demotion. Ledger row `macro/Brent-Nov13` updated in-cell with the full-year figures. |
| Catalyst: OPEC+ Nov 29 deferral of 2027 decisions to Jun 6, 2027 | Confirmed | 42nd OPEC and non-OPEC Ministerial Meeting, Nov 29, 2026: no 2027 quotas set; decision on required production levels deferred to the 43rd ministerial meeting **June 6, 2027**, or earlier if market conditions permit; capacity-assessment consultations to conclude by end-Mar 2027; Q1 2027 targets unchanged per delegates (OPEC press statement; Reuters via BusinessDay). |
| Oil Dec 3: WTI $84.36 / Brent $92.94 | Confirmed | See regime table — WTI ✓; Brent ~$3 above the dossier's ~$90. |

## UFO — space (cause 8 / necessity 6 / catalyst 4 / basket 5 / price 9) — BUY, verified

| Claim | Verdict | Evidence |
|---|---|---|
| Basket: 0.75% fee; top-10 ~56–58%; ~15.5% private SpaceX | Confirmed | Procure fact sheet Sep 30, 2026: 0.75% fee, 64 holdings. Top-10 56.22% (Schwab Nov 27, 2026) to 56.53% (stockanalysis). SpaceX (SPCX) largest holding: 14.75% (stockanalysis, current) to 16.05% (mid-Oct 2026); Schwab Nov 27: 14.9%. "15.5%" sits inside the recent range. |
| Necessity: SpaceX flew 165 orbital Falcon 9 missions in 2025 | Confirmed | Space.com Dec 2025 year-end summary: 165 orbital Falcon 9 missions in 2025, sixth straight annual record; plus 5 non-orbital Starship test flights = 170 total. Matches the ballot. |
| Catalyst 4: no confirmed date for Starship Flight 16 | Confirmed as scored | As of Dec 3, 2026 SpaceX has announced no date for Starship Flight 16 (Orbit Economics checked Dec 3, 2026; FAA planned-launches list does not include it). The Dec 16 tracker date is not a SpaceX confirmation: US Coast Guard Dec 16 reentry warning is not a launch date; Wikipedia Dec 16 is a planning target (NET Dec 10). Catalyst stays 4; the buy rests on `stabilizing == True`. |
| Cause: "+15% 1Y" | Confirmed — flag: window/method-dependent | Price return to Dec 3, 2026 is **+15.2%** (Finnhub 15.23%; Orbitalpha +15.2%) — matching the ballot. Total-return windows give more: +19.01% over 12 months to Dec 1 (PortfolioSlab, unchanged from the ledger row) to +24.3% Dec 1-to-Dec 1 (ETF Database 24.32%; ETFIQ). The ballot's +15% is a valid price reading, not contradicted; if anything it understates the total return. No demotion. |

## Core bucket

**No core rows this run.** scores.csv contains zero rows with `bucket == core`. Nothing to verify under the core
bucket; the check was considered and is recorded here for the audit trail.

## Ledger changes

- **12 new rows appended** to `log/catalysts.md` (confirmed table): `semis/WSTS-Autumn26`, `macro/yields-Dec3`,
  `macro/oil-Dec3`, `gold/gold-Dec3`, `macro/DXY-Dec3`, `macro/payrolls-Dec4`, `macro/CPI-Dec10`, `macro/PCE-Dec23`,
  `ai/robot/Tesla-FSD-Dec15`, `ai/robot/China-robots-Dec29`, `macro/Nasdaq-Nov26`, `macro/BTC-Dec3`.
- **15 existing rows re-verified in-cell** (no retractions): FOMC, CR `defense-us/12-11`, Cameco-FY, WSTS (Spring),
  TradeTech-LT, Uranium-Oct31, Brent-Nov13 (IEA OMR full-year figures added), CES-2027, AMD-CES, Micron,
  Broadcom, oil-Nov29, FOMC-Dec3, Nvidia-subpoena-Dec2, UFO-1yr.
- **0 rows RETRACTED.** No cited source contradicted any live ledger row.
- **Disputed table:** GTC 2027 start date re-checked and stays Disputed (FAQ Mar 14–18 vs homepage Mar 15–18);
  note appended in-cell. No new Disputed rows.

## Verdict summary

- **Verified, no demotion:** XSD, XAR, AIQ, NLR, GLD, PICK, AMLP, UFO (8 of 8 buys).
- **Demoted:** none.
- **Regime premises:** FOMC Dec 8–9 / Dec 9 decision, 10y above 5%, oil, Nasdaq November, BTC, gold, silver, DXY,
  CR Dec 11 — all confirmed (Brent $92.94 vs dossier ~$90 is the only imprecision; dossier pricing range ~94–96%
  sits inside the Dec 1–3 snapshot range).
- **Flags for the memo (no demotion):** WSTS ballot figure is the Autumn 2025 forecast — Autumn 2026 is $1.8T
  (+126.6%); NLR top-10 is now ~68.7% (Dec 2) vs the ballot's ~58–62% (Sep 30 N-PORT); IEA 2026 oil demand is
  102.3 mb/d (2027: 104.3), not 104–105 for 2026; Tesla FSD Dec 15 is a *possible* vote, outcome not certain;
  UFO 1Y is +15% price / +19–24% total return depending on window; ICSG sees a 368,000t refined-copper surplus
  in 2027.
