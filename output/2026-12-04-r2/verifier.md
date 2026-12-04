> Run by: Opus 5.5 (claude-opus-5-5) — full panel

# verifier — 2026-12-04-r2

Scope: every fund the rule buckets `buy` (no `core` this run): PSI, BAI, NLR, COPX, GLD, VNM, AMLP. Also the regime
premises the memo opens on. Each was checked on issuer / agency / exchange / company IR sources where reachable
(uncapped searches, WebFetch, SEC EDGAR full-text search, Treasury XML). Checked 2026-12-04, about 07:00-07:30 ET.
I did not edit scores.csv or the ballots.

| fund / premise | claim | verdict (CONFIRMED / CONTRADICTED / UNCONFIRMED) | evidence (source + date) |
|---|---|---|---|
| regime | FOMC decision Dec 9 (Dec 8-9 meeting) | CONFIRMED | federalreserve.gov fomccalendars.htm (fetched): "December 8-9*", SEP meeting; last update Nov 18, 2026 |
| regime | ~92-96% of a 25bp hike priced | CONFIRMED | CME FedWatch via btcc/Coinness flash, Dec 3, 2026: 25bp 91.9%, 50bp 8.1% (so any hike is ~100%); ledger FOMC-Dec3 row has 91.5-96.1% across Dec 1-3 snapshots. 91.9% is at the bottom edge of "~92-96%" |
| regime | SOX in a bear market, ~-35% from its Jun 22 record; >10% falls in both Oct and Nov, first since 2008 | CONFIRMED (secondary) | 24/7 Wall St Dec 1, 2026: SOX -11.7% in Nov, "35% drop from its June peak", second straight >10% month, first since 2008; SOXX -17.08% Oct / -12.25% Nov. I did not reach a primary index-level series (Nasdaq) |
| regime | bitcoin ~-25% in Nov, worst since 2022, ended near $59k | CONFIRMED | The Block Dec 1 (~-24%), Decrypt (~-25%), CoinGlass via Coinstats (-23.12%), all "worst month since June 2022"; month-end ~$59-60.4k. Note: BTC fell below $51k on Dec 3 (ledger BTC-Dec3), so the regime is worse than the memo states |
| regime | Nov payrolls (BLS, Dec 4, 8:30 ET) | UNCONFIRMED — not yet released when checked | Checked ~07:20 ET, before release (bls.gov blocks automated fetches). Consensus ~86-90k vs Oct +165k; unemployment 4.1% expected (CNBC Dec 3, FactSet). The orchestrator should read the print before publishing |
| PSI (semis) | Nvidia Q3 FY27 (Nov 17): revenue $115.8bn (+103%), data centre $107.6bn, Q4 guide $130bn | CONFIRMED | investor.nvidia.com "NVIDIA Announces Financial Results for Third Quarter Fiscal 2027" (Nov 17, 2026); EDGAR 8-K Item 2.02, acc. 0001045810-26-000088. Guide is $130.0bn ±3% total revenue; no China DC compute assumed |
| PSI (semis) | Jensen Huang resigned as Nvidia CEO Nov 11-12 (cause ballot: SMH "lost its CEO") | CONFIRMED but STALE / misleading as written | The resignation is real: EDGAR 8-K acc. 0001045810-26-000082 (filed Nov 12; board accepted Nov 11); nvidianews "NVIDIA Announces CEO Transition". But the board REINSTATED him: 8-K acc. 0001045810-26-000090 (filed Nov 23; Item 5.02 "On November 22, 2026 ... reinstated"); investor.nvidia.com "NVIDIA Board Reinstates Jensen Huang as President CEO and Board Director". Huang has been CEO since Nov 22. The board investigation continues. Affects SMH's -1 (not a buy). PSI's cause 7 does not use it |
| PSI (semis) | Micron FQ1 FY27 results Thursday Dec 17, 2026 (catalyst 8 / semis floor) | CONFIRMED | Micron release via Nasdaq/GlobeNewswire "Micron Technology to Report Fiscal First Quarter Results on December 17, 2026" (Nov 19, 2026): call Thu Dec 17, 2:30 p.m. MT. Guide $61.5bn ±$1.5bn, EPS $38.15 (Q4 FY26 release, Sep 30). Live ledger row re-verified |
| PSI (semis) | Broadcom FQ4/FY26 results Wed Dec 9, 2026 after close | CONFIRMED | investors.broadcom.com release + IR event page "Q4 2026 Broadcom Earnings Conference Call": Dec 9, 2:00 p.m. PT / 5:00 p.m. ET; guide ~$34.8bn (+93%), op margin ~66%. Live ledger row re-verified |
| PSI (basket) | AVGO 5.3% top holding, top-10 44.6%, 32 names, fee 0.55% | CONFIRMED (weights) | stockanalysis.com/etf/psi/holdings (as of Dec 2, 2026): AVGO 5.30%, MU 4.97%, AMD 4.93%, ... NVDA 4.49%; 32 holdings. Fee not re-checked |
| BAI (ai/robot) | Cause 7: AI de-risking with demand data intact (Nvidia Nov 17) | CONFIRMED | Same Nvidia Q3 FY27 release as above |
| BAI (ai/robot) | EU TCMV Dec 15, 2026, item 4 "Tesla Assisted Driving" (possible vote): ai/robot floor, catalyst 7 | CONFIRMED | A Commission spokesperson told Reuters (Nov 25-26, 2026; via electrek / electrive / thenextweb) the meeting moved from Dec 1 to Dec 15. Draft agenda dated Nov 24, item 4 "with possible vote". Live ledger row re-verified. Outcome two-way (Sweden/France critical; Italy provisional approval Nov 20) |
| BAI (basket) | 5.6% "private Anthropic" stake (a hidden illiquid mark) | CONTRADICTED (weight confirmed, "private" wrong) | Anthropic listed on Nasdaq as ANT on Nov 19, 2026 (IPO $83, ~$81bn raised, closed day one $97.17; CBS / Forbes / Yahoo Finance Nov 19-20). stockanalysis BAI holdings (Dec 2): ANT 5.60%, #3 holding, 71 names. The position is now a listed stock, which removes the flaw the ballot priced in. Direction favours BAI, so this is not load-bearing against the buy |
| NLR (nuclear) | Cause 8: liquidity shock; record long-term uranium ~$96/lb while equities sold | CONFIRMED (figure stale-low) | cameco.com uranium-price page: month-end long-term $98.50/lb Nov 30, 2026 ($98.00 Oct 30), above the ballot's $96 (a September figure); spot $89.78 Nov 30. The long-term contract price is higher than the ballot says, so the cause is stronger, not weaker |
| NLR (nuclear) | Cameco Q4/FY2026 results before market open Feb 12, 2027 (catalyst 7) | CONFIRMED | SEC EDGAR full-text search: Cameco 6-K ex-99.1, acc. 0001193125-26-439858, filed Oct 30, 2026, contains "February 12, 2027" (Q3 release: "plan to announce ... before markets open on February 12, 2027"). Live ledger row re-verified |
| NLR (basket) | Top-10 68.7%, PEG 10.5% top, utilities beside miners | CONFIRMED | stockanalysis NLR holdings (Dec 1, 2026): PEG 10.50%, CEG 9.97%, Fortum 8.10%, CCJ 7.66%, CGN 7.26%; top-10 68.67%; 28 names |
| COPX (base-metals) | Cause 8: record-low Chinese spot TCs -$247.20/t (Nov 6) against futures selling | CONFIRMED with date correction | SMM (news.metal.com, Nov 28, 2026): index -$223.48/dmt Nov 27, after four straight weekly rises, +$24.20 from the Oct 30 low (≈-$247.7). Nov 6 ≈-$247.35 (SMM, via Fastmarkets comparison); Mysteel -$245.33 Nov 6. The ~-$247 record-low zone is real, but the trough was the Oct 30 print and TCs have eased for 4 weeks. Still deeply negative; the +1 for physical tightness survives |
| COPX (base-metals) | Copper -15.7% in Nov / bear market, physical tight | UNCONFIRMED (not re-found primary) | Not re-checked on an exchange series. Consistent with the scan (COPX dd_52w -0.33). Not load-bearing beyond the TC fact |
| COPX (catalyst) | Refined-copper 15% Sec. 232 duty from Jan 1, 2027 still only a proposal (catalyst 4) | CONFIRMED | Proclamation 10962 (90 FR, FR Doc 2025-14893) frames it as "will consider"; CRS IN12614; CNBC Aug 14, 2026 "pending". No 2026 decision or proclamation found. Ballot's band 4 is consistent. COPX is a buy on cause + stabilizing, not catalyst |
| COPX (basket) | Flat ~5% weights, BOL 5.4% top, top-10 49.8% | CONFIRMED | stockanalysis COPX holdings (Dec 1, 2026): Boliden 5.36%, BHP 5.32%, Teck 5.25% ...; top-10 49.76%; 46 names |
| GLD (gold) | Cause 7: gold -6.4% in Nov, third straight monthly loss; dollar 20-month high; hike odds ~94% | CONFIRMED | Reuters via Kitco Nov 30, 2026 ("heads for third monthly drop on higher dollar and rate-hike bets"); oilprice Dec 1 (-6.4%, -31% since late Feb); TMGM: dollar 20-month high. Ledger DXY-Dec3: 21-month high Dec 3 |
| GLD (gold) | 10y at its highest since 2002 | CONFIRMED (October peak) | home.treasury.gov daily par-yield XML: 10y 5.31% Oct 5, 2026, above the 2007 high of 5.26% (Jun 12, 2007), so the highest since 2002. Nov high 5.15% (Nov 13); Dec 3 5.08%. The yield is off its peak but still ~5.1% |
| GLD (gold) | WGC: central banks bought 321t in Q3 2026 | CONFIRMED | gold.org Gold Demand Trends Q3 2026 (Nov 3, 2026): 321t net (+42% y/y), 675t YTD (+6%); WGC expects 2026 ≥ 2025 |
| GLD (catalyst) | FOMC Dec 9 the only dated driver (catalyst 5) | CONFIRMED | federalreserve.gov calendar (above). GLD is a buy on cause + stabilizing |
| GLD (basket) | Physical bullion, fee 0.40%, ~$120bn AUM | CONFIRMED | stockanalysis.com/etf/gld (Dec 3, 2026): fee 0.40%, AUM $120.21bn |
| VNM (vietnam) | FTSE tranche 2 (+20%, cumulative 30%) effective open Mon 22 Mar 2027 | CONFIRMED | LSEG/FTSE Russell "Reclassification of Vietnam ... FAQ, v1.3, August 2026" PDF fetched and text-extracted: Tranche Two review March 2027, Implementation Effective Date "Open Monday, 22 March", +20%, tranching factor 30%. FTSE "will evaluate the ability of index trackers to replicate ... prior to proceeding with the subsequent tranche". Live ledger row re-verified |
| VNM (vietnam) | Catalyst 7 = band 8 -1, the -1 for "USTR's proposed 20% Section 301 tariff on Vietnam (hearings Jan 25)" | CONTRADICTED | ustr.gov release (Nov 25, 2026), re-fetched, verbatim: "consider applying tariffs of up to 35 percent, net of existing Section 301 tariffs, on all goods of Vietnam", to be adjusted toward "a tariff rate of 20 percent, were Vietnam to reach an Agreement on Reciprocal Trade". The proposal is 35%, the highest of the 14 economies (Vietnam MOIT via vietnamnet Nov 25-26). 20% is only the deal rate. Hearing date Jan 25, 2027 confirmed. The ledger china/301 row carried the same "Vietnam 20%" error; a correction note has been appended there |
| VNM (vietnam) | Cause 7: flows, "thesis untouched" (NST Sep 25; Tuoi Tre Aug) | UNCONFIRMED for the Nov leg | The cause sources predate the November slide and do not weigh the Nov 25 USTR proposal: up to 35% on all Vietnamese goods, against an export-led economy, inside the dip window. Not contradicted outright, but "thesis untouched" omits a fresh, dated, fund-wide negative |
| VNM (basket) | Vingroup cluster VIC 8.3% + VHM 7.1% + VPL 3.4%; top-10 52.9% | CONFIRMED | stockanalysis VNM holdings (Dec 2, 2026): VIC 8.32%, VHM 7.12%, VPL 3.35%; top-10 52.93% |
| AMLP (oil/gas) | Cause 7: fee-based midstream, rate headwind, throughput intact despite Brent fall (dd only ~-9%) | CONFIRMED | MPLX release "MPLX LP Reports Third-Quarter 2026 Financial Results" (Nov 3, 2026; finviz reprint): adj. EBITDA $1,859M (+5.3%), gathering volumes +14%, processing +5%, distribution +12.5%, coverage 1.3x. Treasury XML: 10y 5.06-5.08% Dec 1-3. Scan dd_52w -0.09. Caveat: SUN (12.43%) is fuel distribution (margin-based), not pipes |
| AMLP (basket) | 23 names, top-10 ~99%, C-corp tax drag | CONFIRMED (holdings) | stockanalysis AMLP holdings (Nov 30, 2026): EPD 13.84%, MPLX 13.83%, PAA 13.68%, ET 13.07%, WES 12.96%, SUN 12.43%; 23 holdings |
| AMLP (catalyst) | No dated trigger; OPEC+ deferred to June 2027 (catalyst 4) | not re-checked | AMLP is a buy on cause + stabilizing; catalyst not load-bearing. Ledger oil-Nov29 row covers OPEC+ |

## Demotions

- **PSI — stands.** Cause 7 rests on Nvidia's Nov 17 beat-and-raise (confirmed on the 8-K and release). The semis floor and catalyst 8 rest on Micron Dec 17 and Broadcom Dec 9, both issuer-confirmed. AVGO 5.30% is the top holding. The cause ballot's "Huang resigned" is stale (he was reinstated Nov 22, 8-K Nov 23), but that changes only SMH's -1, not PSI.
- **BAI — stands.** Cause 7 (Nvidia data) is confirmed, and the TCMV Dec 15 floor is confirmed. The basket ballot's "private Anthropic" is CONTRADICTED (ANT listed Nov 19), but that error cut BAI's basket score, so correcting it can only help. Not a reason to demote.
- **NLR — stands.** Cameco Feb 12, 2027 is confirmed on the SEC 6-K. Long-term uranium is $98.50 on Cameco's own page, above the ballot's $96, so the cause is stronger. PEG 10.50% is confirmed as top holding.
- **COPX — stands.** The ~-$247 record-low TC is confirmed, with a date correction: the trough was the Oct 30 print, and TCs have eased four straight weeks to -$223.48. Physical tightness is still extreme (benchmark $0), so cause 8 holds; even at 7 it would still qualify. The buy leg is stabilizing; refined-copper 232 status is correctly scored as unconfirmed.
- **GLD — stands.** 10y highest since 2002 (Oct 5 peak 5.31% vs 2007's 5.26%), dollar 20-month high, and hike odds ~92% 25bp / ~100% any hike are all confirmed, as is WGC's 321t of Q3 central-bank buying. The buy leg is stabilizing.
- **VNM — DEMOTE to watch.** VNM is NOT stabilizing, so its buy rests solely on catalyst 7 ≥ 7. That 7 is band 8 -1, and the -1 priced in a "proposed 20%" USTR tariff. USTR's own text proposes up to 35% on all Vietnamese goods (the highest of the 14 economies), with 20% only if a reciprocal trade deal is reached. That is a contradicted load-bearing fact, and the corrected penalty is at least one band heavier, which takes catalyst below 7. The FTSE tranche-2 date itself is confirmed. Separately, the cause ballot's "thesis untouched" (7, exactly at the buy line) does not weigh this Nov 25 fund-wide negative.
- **AMLP — stands.** The fee-based cause is confirmed by MPLX's Q3 volumes and EBITDA growth through the oil fall. The buy leg is stabilizing.

Regime notes for the memo: November payrolls were not out when checked (see table), so read the 8:30 ET print before
publishing. Bitcoin broke below $51k on Dec 3. The 50bp tail is ~8% (Dec 3), not ~0-4%.

## Ledger changes (log/catalysts.md)

- **Re-verified (note appended to the source cell):**
  - Micron Dec 17
  - Broadcom Dec 9
  - Tesla-FSD-Dec15 (TCMV)
  - FOMC Dec 9
  - FOMC-Dec3 pricing
  - Cameco-FY Feb 12, 2027
  - FTSE tranche 2 Mar 22, 2027
  - SMH-Nov (SOX -35%)
  - BTC-Nov30
- **china/301-excess-capacity (Jan 25, 2027): correction note appended.** The row's "Vietnam 20%" detail is wrong per ustr.gov (35% proposed). The date stands, so the row is not retracted.
- **New rows:**
  - vietnam/USTR-301-Vietnam (2027-01-25, live)
  - ai/robot/Anthropic-IPO (2026-11-19, history)
  - base-metals/copper-TC-Nov (2026-11-27, history)
  - gold/WGC-Q3-2026 (2026-11-03, history)
  - macro/10Y-peak-Oct5 (2026-10-05, history)
  - oil/gas/MPLX-Q3 (2026-11-03, history)
- **Retractions:** none. **Disputed:** no new entries.
