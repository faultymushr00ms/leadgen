# FORGE data fact review — 2026-12-05 (scheduled run)

Scope: all 20 files in `data/regions/` (427 records), checked against the repo's own sourced research
(`data/research/forge_corrected_dataset.csv`, `rate_ledger.csv`, `price_to_compare.json`,
`market_increases.json`) and for internal consistency. Live web checks were not possible this run
(sopec-oh.gov and city sites are outside the session's allowed network domains), so every finding below
cites evidence already stored in the repo. **No zone data was changed.** Each item needs a decision
before it is edited or removed under the History rules in CLAUDE.md.

## 1. HIGH — The "AES Ohio 8.71¢ → 10.691¢ (+22.7%)" story is wrong

- `price_to_compare.json` (PUCO Apples to Apples, AES territory, effective 2026-06-01): **AES Ohio = 10.86¢**.
- `market_increases.json` `aes-15` (EnergyChoiceMatters 2026-04-15 and Ohio Energy Ratings 2026-06-08):
  the AES default rate went from about 9.45¢ to 10.856¢, **+15%**, starting June 1, 2026.
- 10.691¢ is **SOPEC's Dayton aggregation rate**. It is not the AES standard offer. 8.71¢ was Dayton's
  prior SOPEC rate. Commit `cddc3cb` (2026-06-01, "Resolve 62 verify zones") copied both numbers, with no
  source, onto zones that are not in Dayton's program.

Records that state this as fact:

| File | Zone | Problem |
|---|---|---|
| dayton_sw_ohio.json | Dayton | Says the aggregation "expired" and accounts are on AES standard supply "with no contract"; status `rollover`; `supplier: SOPEC`; `rateChange` 22.7 with no `previousRate`; "biggest rate shock in the state". Research row (SOPEC Dayton page, 2026-10-14): Dayton is a SOPEC member since 2021, **10.691¢ 100% renewable until June 2027**, supplier AEP Energy. So the program is still active. |
| dayton_sw_ohio.json | Riverside | Says the program ran out and accounts flipped to the AES default. Research (SOPEC Riverside page): **10.691¢ through June 2027**. |
| dayton_aes_suburbs.json | Beavercreek | Unsourced 10.691 / 8.71 values and a hook saying "AES just jumped their standard rate 22.7%". City page (research, confirmed): **Constellation 8.699¢, Aug 2025 – Dec 2026**. |
| dayton_aes_suburbs.json | Huber Heights | Unsourced 10.691 / 8.71 values. Research (SOPEC page): **11.19¢ through June 2027** (escalate-call tier). |
| dayton_aes_suburbs.json | Urbana, Xenia | Unsourced 8.71 prior (Urbana also stores 10.691 as its current rate). These came only from `cddc3cb`. |
| dayton_aes_suburbs.json | Miamisburg, Centerville, Vandalia | `previousRate` 8.71 is left over from `cddc3cb`. These are MVCC/Constellation towns, not SOPEC-Dayton. |
| CLAUDE.md:129 | — | Repeats "8.71¢ → 10.691¢ June 2026 (+22.7%)". |
| tests/test_rate_change.py:89, :198 | — | Pins Dayton `rateChange == 22.7`. That test must change together with the data. |

## 2. MEDIUM — Orphan or contradicted `rateChange` values

- `cincinnati_duke.json` Sharonville: `rateChange` 42.9 with no current rate. The stored figures (9.39 → WGL 10.276) give **+9.4%**.
- `toledo_lucas_noac.json` Washington Township (Wood): `rateChange` 13.0 with no current rate. The stored figures (8.63 → 11.09) give **+28.5%**. The zone is also a Wood County Dynegy program sitting in the NOAC file.
- `dayton_sw_ohio.json` Dayton: 22.7 (see section 1).

## 3. MEDIUM — Unsourced figures still shown as current

- `cincinnati_duke.json` Norwood: the 6.67¢/7.03¢ prior and **+55.8%** have no source. Research only confirms 10.39¢.
- `columbus_aep.json` Gahanna: SOPEC 9.756 → 11.162, confidence `high`, `sourceUrl` null. The investigation queue says escalate-call.
- `sopec_columbus_suburbs.json` Grandview Heights: stores 11.162 (the SOPEC green number). Research (Dynegy): **10.79¢, Jun 2026 – Dec 2027**.
- 51 records have `confidence: "high"` with `sourceUrl: null`. 83 records hold a `currentRate` with no `sourceUrl`.

## 4. MEDIUM — Live values that differ from research rows marked confirmed

These may have been held on purpose under the one-publisher rule (Akron's note says so). Please confirm:

- **NOAC (10 zones: Toledo, Perrysburg, Maumee, Sylvania, Oregon, Lucas Co., Rossford, Northwood, Waterville, Holland):** live 9.75¢. Dynegy research (confirmed): **9.86¢, May 2026 – Jun 2028**. CLAUDE.md also says 9.75¢. Whitehouse is listed in SOPEC research at 10.171¢.
- Hamilton Township (Warren): live 9.2. Township page: **10.21 through Jan 2028**.
- Licking County / Pataskala: live 10.01. Dynegy (confirmed): **10.29**.
- Green (Summit): live 9.24. NOPEC map (confirmed): **9.48**.
- About 15 Cincinnati-area Dynegy towns (Anderson, Fairfield, Springdale, Colerain, Delhi, Forest Park, Deer Park, Mariemont, Miami Twp, St. Bernard, Kenwood/Symmes, Clearcreek, Pierce, Liberty, Oxford): live values differ from the Dynegy posting. These are one-publisher "likely" rows.

## 5. LOW — Statuses that today's date has made stale

- The MVCC towns (Miamisburg, Centerville, Vandalia, Troy, Kettering, Fairborn, Monroe) store Constellation 9.049¢ through December 2026. Dynegy 11.53¢ (11.73¢ renewable) starts December 2026, which is now. Monroe is still `stable` with a hook that says "locked … through end of year".
- `columbus_aep.json` Westerville has no `lastVerified`.

## Not flagged (by design)

Co-op `supplier: Buckeye Power Inc.` and `utilityParent: Buckeye Power` match the CLAUDE.md market facts.
NOPEC entries in AEP territory (Reynoldsburg, Powell, Lancaster, Tiffin, Plain City/Township) are sourced
to city pages from 2026-10-22.
