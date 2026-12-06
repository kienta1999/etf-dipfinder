> Run by: Muse Spark (muse-spark-1.3) — full panel

# Verifier — ETF dip panel, 2026-12-06

Scope: the 11 buy rows in `output/2026-12-06/scores.csv` (PSI, XAR, QTUM, GLD, REMX, PICK, NLR, SLV, XOP, UFO, VNM), the regime premises in `output/2026-12-06/dossier.md`, and the core-bucket check (consolidate.py bucketed zero core rows). Verification only — nothing was re-scored and `scores.csv` and the ballots were not changed.

## Summary

- **Claims checked: 95 — 89 CONFIRMED, 2 CONTRADICTED, 4 UNVERIFIED.**
- **No contradiction changes any buy.** The two contradictions are dossier wordings (ARKX described as "SpaceX-concentrated"; BTC "first below $50k since Feb 2024"), not load-bearing claims for any buy. Both should be corrected in the memo.
- **Core check: zero core is correct.** No broad fund that is not a buy meets cause ≥ 7 AND necessity ≥ 8 AND not thin AND leads its theme.
- **New dated events confirmed this run and appended to `log/catalysts.md`:** MOFCOM Announcement No. 59 (gallium/germanium/antimony suspension extended to Jan 27, 2027); FCC Starmind authorization Nov 25, 2026; Nvidia Form NT 10-Q filed Dec 4, 2026 (10-Q due Dec 9, 2026).

## PSI — semis

- **CONFIRMED — Micron >75% of 2027 output committed.** FQ4 FY2026 earnings call, Sep 30, 2026; CEO reiterated Nov 18, 2026 ("75% of 2027 sold out").
- **CONFIRMED — Memory tight through 2028, no line of sight to balance.** Micron FQ4 FY2026 call and Nov 2026 management commentary.
- **CONFIRMED — Micron Q1 FY27 guide: revenue $61.5B ±$1.5B, adj EPS $38.15.** Micron FQ4 FY2026 call, Sep 30, 2026.
- **CONFIRMED — NVDA Q3 FY27 revenue $115.8B, +103% y/y.** Nvidia Form 8-K, Nov 17, 2026 (already in ledger, row 276).
- **CONFIRMED — PSI fee 0.55%, ~30–32 holdings, top 10 ~49.4–49.55%.** Invesco fact sheet / etf.net, Dec 4, 2026.
- **CONFIRMED — AVGO largest holding ~5.14–5.3%.** etf.net, Dec 4, 2026 (AVGO 5.14% #1); catalyst's "~5.3%" consistent.
- **CONFIRMED — Equipment tilt.** Invesco fact sheet: semiconductors 53.02%, semiconductor materials & equipment 46.98%.
- **Note (not a contradiction) — TrendForce Nov 20, 2026 warned Chinese cloud order cuts could push NAND contract prices down from Q2 2027; BNP Paribas Exane downgraded Micron Nov 24, 2026.** Bears on the durability of the tightness, not on the verified facts above.

## XAR — defense-us

- **CONFIRMED — Fee 0.35%, 50 holdings, modified equal weight, LMT 3.49% top holding.** SSGA, Dec 3, 2026.
- **CONFIRMED — AUM $4.7B (Dec 3) vs ~$5.1B (Nov 2026).** Date-vintage variance only; both readings accurate for their dates.
- **CONFIRMED — Senate FY27 defense bill nearly $1.1T discretionary; administration request $1.5T ($1.15T base + $350B reconciliation); unveiled Nov 17, 2026.** Senate Appropriations summary; Breaking Defense, Nov 17, 2026.
- **Note — Continuing resolution expires Dec 11, 2026.** Last re-verified Dec 4, 2026; no new stopgap text as of that day. Dec 5 status was NOT re-checked this run.

## QTUM — ai/robot

- **CONFIRMED — Fee 0.40%, 86–91 holdings, top 10 18.5%, largest Arqit 2.61% / Global Unichip ~2.1% (vintage-dependent).** Defiance / etf data, Dec 2026.
- **CONFIRMED — AUM $4.62B.** Dec 2026.
- **Note — NVIDIA GTC 2027 start day still Disputed (Mar 14 vs Mar 15) on nvidia.com itself; GTC was not used for any 7+ catalyst score this run.** Ledger row carried forward.

## GLD — gold

- **CONFIRMED — World Gold Council Q3 2026 (Nov 3, 2026): central banks net 321t, +42% y/y, highest since Q4 2024; YTD 675t, +6% y/y.**
- **CONFIRMED in substance — Cause's "289t Q2 +62% y/y" is a minor vintage variance.** The Q3 report's revised table shows Q2 2026 = 296.3t. Substance (record central-bank pace) stands.
- **CONFIRMED — GLD AUM $123.86B, fee 0.40%.** SSGA, Dec 4, 2026. The basket's $131.9B was the Nov 4 vintage — accurate for its date.

## REMX — rare-earth

- **CONFIRMED — DFARS Jan 1, 2027 driver date.** Carried in ledger (re-verified in prior runs).
- **CONFIRMED — Pentagon waiver story, Dec 4, 2026.** Bloomberg, Dec 4, 2026: the Pentagon told major contractors it will grant case-by-case waivers in urgent cases after Jan 1, 2027. MP Materials −4.9%, USA Rare Earth −4.1% on Dec 4. This softens the DFARS Jan 1 driver (supports cause's REMX 7 rather than 9–10) but does not move the date. Policy signal, not a dated event — no ledger row.
- **CONFIRMED — MOFCOM Announcement No. 59 of 2026 (NEW dated event, appended to ledger).** Signed Nov 23, published Nov 24, 2026: extends the suspension of the US-only gallium / germanium / antimony / superhard-materials ban (Clause 2 of MOFCOM Announcement No. 46 of 2024) from Nov 28, 2026 to **Jan 27, 2027**. The ledger previously only had No. 58 (Oct-2025 package suspended to Jan 10, 2027) and a note that the gallium suspension "ends Nov 27, 2026 and is NOT covered by No. 58" — that note is now stale. Two-way: the ban stays suspended longer, softening the Jan 1 DFARS driver.
- **CONFIRMED — REMX fee 0.53%, net assets $1,448.12M, 37 holdings, top 10 61.56%, SQM 8.69% largest.** VanEck fact sheet, Oct 31, 2026.

## PICK — base-metals

- **CONFIRMED — Yangshan copper premium record $500/t, Nov 19, 2026.** ING, Nov 20, 2026; Reuters.
- **CONFIRMED — SHFE copper stocks 27,642t, lowest since Dec 2023, under 1 day of Chinese consumption.** Nov 2026.
- **CONFIRMED — LME copper −20%+ from the September record ~$14,875/t.** Dec 2026.
- **UNVERIFIED as stated — "Funds cut $9.7B of futures in 8 weeks."** Not directly re-found in sources checked this run. Not load-bearing for the buy (premium + inventory data carry the cause claim).
- **UNVERIFIED as stated — "Physical cover ~2 days."** Not directly re-found in sources checked this run. Not load-bearing for the buy.

## NLR — nuclear

- **CONFIRMED — Uranium spot $90.02/lb (Nov 20) and ~$89.70 (Nov 25, 2026).** TradeTech / Cameco-published series.
- **CONFIRMED — Term price record $99/lb.** TradeTech, Oct 31 / Nov 17, 2026.
- **CONFIRMED — Cameco month-end Oct 31, 2026: spot $91.55, long-term $98.00.** Cameco uranium-price page.
- **CONFIRMED — Cameco closed $65.64 on Nov 30, 2026, ~51% below its $135.24 high.**
- **CONFIRMED — Cameco Q3 production 3.5M lb vs 4.4M on the extended Key Lake mill outage.** Cameco Q3 results, Oct 30, 2026.
- **CONFIRMED — NLR fee 0.52%, $4.2B net assets (Dec 6), 26 holdings, Cameco 8.41% largest, top 10 61.1%.** VanEck, Dec 6, 2026; N-PORT Sep 30, 2026 (Cameco 8.16%, top 10 62.28%, 25 holdings, net assets $3.55B) — vintage-consistent.

## SLV — silver

- **CONFIRMED — Silver record $121.65/oz, Jan 26, 2026; ~$52 by Nov 4, 2026.**
- **CONFIRMED — Silver Institute / Metals Focus interim review, Nov 12, 2026: 6th straight annual deficit, 35 Moz; ETP holdings down 55M oz YTD; industrial demand ex-PV +4.5% to 492 Moz; PV silver demand fell ~19–20% (thrifting / substitution accelerating).**
- **CONFIRMED — SLV fee 0.50%.** AUM $21.8B (Dec 4) vs the basket's $28.9B (Oct 14 vintage) — date-vintage variance only.
- **UNVERIFIED as attributed — "~4.9% NAV discount Oct 14" attributed to SLV.** The −4.91% Oct 14 reading re-found belongs to SIVR, not SLV (YCharts); SLV's own Oct 14 discount could not be re-verified from the sources checked. The underlying point (Oct 2026 NAV dislocation episodes) is supported by ETFIQ (160 days >1% deviation in the past year, 95% band ±5.06%). Not a buy-changer; the 1-point basket dock rationale stands.

## XOP — oil/gas

- **CONFIRMED — WTI Dec 1, 2026: spot $86.72 (EIA via FRED), futures settle $86.41, +4.87%.**
- **CONFIRMED — XOP fee 0.35%, RRC 3.61% top holding, 51 holdings.** SSGA, Dec 3, 2026. AUM $3.6–4.1B by date.
- **UNVERIFIED — Basket's "~34% refining/integrated slice" was not separately re-checked this run.** Not load-bearing for the buy.

## UFO — space

- **CONFIRMED — UFO holds MORE SpaceX than ARKX.** UFO ~16.69% (Oct 9, 2026 issuer files; 14.68% Dec 3, per stockanalysis) vs ARKX ~11.48% (Oct 9; 11.10% Dec 3).
- **CONTRADICTED — Dossier's provisional wording "ARKX is SpaceX-concentrated" is wrong.** UFO is the more SpaceX-concentrated fund. The basket ballot's correction stands. No buy impact: UFO's buy rests on stabilizing + theme_rank 1 under the rule, and the verifier does not re-score.
- **CONFIRMED — ARKX off-theme big tech: Deere ~6.5%, NVDA ~5.4%, Amazon ~5.6%.** TipRanks, Nov 20, 2026.
- **CONFIRMED — FCC Starmind authorization, Nov 25, 2026 (NEW dated event, appended to ledger as a history row, no floor).** FCC authorized SpaceX's Starmind constellation of up to 1 million orbital data-center satellites; first satellite by Nov 25, 2033, 10% by 2035, 50% by 2038, full by 2040; conditional — the debris-mitigation plan for satellites above 600 km was not approved. Supports UFO/ARKX cause/necessity claims; the deployment clock is 2033, so it sets no catalyst floor (catalyst already scored space 3).

## VNM — vietnam

- **CONFIRMED — VN-Index 1,669.74 close, Dec 2, 2026 (from 1,800+).**
- **CONFIRMED — Foreign net selling ~$5B YTD (127,000B VND through Nov 19; 135,000B VND through Dec 2, 2026).**
- **CONFIRMED — Vietnam GDP +9.95% in Q3, fastest since 2022.**
- **CONFIRMED — FTSE Vietnam tranche 2, Mar 22, 2027.** Carried in ledger (re-verified in prior runs; not re-searched this run).
- **CONFIRMED — VNM fee 0.66%, net assets $469.49M, 61 holdings, top 10 53.66%, Vingroup 8.28% largest.** VanEck fact sheet, Oct 31, 2026.

## Regime premises

- **CONFIRMED — Dec 4, 2026 risk-off session.** S&P 500 −1.47% (dossier said −1.50% — rounding only), Nasdaq Composite −2.37%, Nasdaq-100 / QQQ −2.6%.
- **CONFIRMED — Nov jobs report weakness.** Payrolls −6,000 vs +90k expected; unemployment 4.0%; Sep/Oct revised −78k.
- **CONFIRMED — OpenAI, WSJ Dec 3, 2026, verbatim.** $50B annualized revenue at end of November, flat vs two months earlier, nearly 20% below the internal Q4 outlook; GPT-6.2 lackluster debut.
- **CONFIRMED — FOMC pricing.** Dec 4 post-jobs CME FedWatch: 25bp hike 94.6%, 50bp 5.4% (CME's own video); Dec 3 snapshots 91.5% / 8.5%. The dossier's "~92–96% 25bp, 50bp tail ~8%" matches the Dec 3 snapshots; post-jobs the 50bp tail is ~5.4% — minor staleness, not a contradiction. Decision Dec 9, 2 p.m. ET; current range 3.75–4.00%.
- **CONFIRMED — 10y yield.** Dec 4 close ~5.01–5.02%; the dossier's ~5.02–5.08% range covers it.
- **CONFIRMED — BTC below $50k on Dec 4, 2026.** IBIT −$528.4M (98.6% of −$535.7M total spot-BTC ETF outflow, Farside / SoSoValue); liquidations ~$3.62B in 24h (CoinGlass); BTC fell through $42,000 overnight (Coinbase low $41,679; Bitstamp $41,666; lowest since Jan 2024); Standard Chartered halved its BTC targets.
- **CONTRADICTED (wording) — BTC "first below $50k since Feb 2024" (dossier) is the weaker reading.** The cause ballot says "first since Aug 2024", which is better supported: BTC traded ~$49k on Aug 5, 2024. Ledger row 392 already records "sources split on Feb vs Aug 2024" and row 381 records Dec 3 below $51k as "lowest since Aug 2024". Correct the memo to Aug 2024. No buy impact — crypto is avoid either way (IBIT, WGMI, ETHA all vetoed).
- **CONFIRMED — Nvidia Form NT 10-Q (NEW dated event, appended to ledger as a history row, no floor).** Filed Dec 4, 2026 after close (4:45 p.m. ET): material weaknesses in financial-reporting controls, prior control opinions (incl. PwC's) withdrawn, 10-Q due Dec 9, 2026 under the 5-day Rule 12b-25 extension. NVDA −7.81% to $138.81 on Dec 4. No existing ledger row covered this filing.
- **Carried forward, NOT re-searched this run (already in ledger):** Broadcom Q4 Dec 9, 2026; Micron FQ1 Dec 17, 2026; TCMV Dec 15, 2026; FTSE Vietnam tranche 2 Mar 22, 2027; DFARS Jan 1, 2027; CR expiry Dec 11, 2026; OPEC+ 43rd ministerial Jun 6, 2027 (ledger row 340, re-verified Dec 4, 2026 — no append needed); NVDA FQ3 +103% (ledger row 276).

## Core-bucket check

**Zero core is correct.** No broad fund (utilities, grid/infra, gold, staples, industrials, materials, realestate, banks) that is not a buy meets cause ≥ 7 AND necessity ≥ 8 AND not thin AND leads its theme:

- GLD is already a buy — buy wins over core.
- GDXJ / GDX have necessity 6 < 8.
- Banks (KBE / KBWB / KRE) have cause 5.
- DTCR (real estate) has cause 5.

No fund qualifies for core. No change to `scores.csv`.

## Ledger appends made by this verifier (2026-12-06)

1. `rare-earth | No59-2026` — MOFCOM Announcement No. 59 of 2026: US-only gallium / germanium / antimony suspension extended to Jan 27, 2027.
2. `space | Starmind-Nov25` — FCC Starmind authorization, Nov 25, 2026 (history row, no floor).
3. `ai-semis | NVDA-NT10Q-Dec4` — Nvidia Form NT 10-Q filed Dec 4, 2026; 10-Q due Dec 9, 2026 (history row, no floor).

The Pentagon Dec 4 waiver story is a policy signal, not a dated event — no ledger row. The OPEC+ Jun 6, 2027 date is already in the ledger (row 340) — not duplicated.
