# FORGE data audit for non-factual content, 2026-11-30

Scope: all 427 zone records in `data/regions/*.json`. This was a scheduled, unattended run.
Checks covered rate math, contradictions between fields, records against the repo's own sourced
Price to Compare (`data/research/price_to_compare.json`), stale time-relative claims, and a web
spot-check of the electric co-op roster. The web check could reach search only. ohioec.org and
ohiocoopliving.com are blocked in this environment.

## Fixed in this run

All fixes follow the History rules in CLAUDE.md. Each removal has a one-line note in
`data/history/removal_notes.jsonl`, and the notes do not repeat the removed value.

| Zone | Field | Change | Basis |
|---|---|---|---|
| Ohio Valley Electric Cooperative | record | Deleted | No Ohio co-op by this name exists. Ohio Valley Electric *Corporation* (OVEC) is a Piketon wholesale generator. Jackson County is served by Buckeye Rural Electric. |
| The Frontier Power Company | notes, region, utilityParent | HQ changed to Coshocton. Territory changed to Coshocton/southern Tuscarawas. Region changed to Central Ohio. Parent changed to Buckeye Power. | The stored HQ (Weston) and counties (Wood/Sandusky/Hancock) were wrong. |
| Firelands Electric | notes | HQ changed from Norwalk to New London | Co-op business listing |
| Tri-County Rural Electric | notes | HQ changed from Defiance to Malinta | Midwest Electric article names "Tricounty REC (Malinta)" |
| Lorain-Medina Rural Electric | notes | HQ changed from "Oberlin area" to Spencer (older listings say Wellington) | Co-op filings and newsletters |
| South Central Power, Midwest Energy & Communications | utilityParent | Changed from null to Buckeye Power | Buckeye serves the 24 Ohio co-ops plus Michigan-based MEC |
| Sharonville | rateChange | Removed the orphan 42.9% | No current rate on file. The figure doesn't match any stored rate pair. |
| Washington Township (Wood) | rateChange | Removed the orphan 13.0% | No current rate on file. The notes say the rate in effect was not found. |

## Needs your decision (not changed)

1. **The co-op roster is incomplete.** Three real Buckeye members have no record: Hancock-Wood Electric (North Baltimore), Midwest Electric (St. Marys), and North Western Electric (Bryan). The placeholder "Ohio Electric Co-ops — 2 Unconfirmed" can be replaced with them. The LMRE note "shares management federation with North Central Electric" is unsourced.
2. **The Duke default of 10.70¢ is stale.** 27 Duke-area zones say "Duke default/PTC 10.70¢", last verified June 2026. The repo's sourced Duke PTC is **10.49¢** (Oct 2026). That figure is the residential PTC, not a commercial rate. Hooks such as St. Bernard and Morgan Township state 10.70¢ as current. Some also set `currentRate: 10.7`.
3. **The AES default figure is contradicted.** Dayton and the AES suburbs (Beavercreek, Huber Heights), plus CLAUDE.md, say AES standard is 10.691¢ (+22.7%). The repo's sourced AES PTC is **10.86¢**, effective 2026-06-01 to 2027-05-31. Dayton also has `currentRate` 8.71 (the expired rate), `previousRate` null, `rateChange` 22.7, and supplier "SOPEC", and it has no source.
4. **Stale time-relative hooks** were last verified June 2026: Colerain, Delhi, and Oxford ("expires this month"), Anderson, Fairfield, Silverton, and Clearcreek ("renewal imminent / right now"), and Seven Mile ("on Duke default for 9 months"). These were true-ish when written but are false today.
5. **Speculation is stated as fact.** Wayne Township (Warren) says "Likely Dynegy in the 9.5–10.3¢ range" with no source. Hamilton Township (Warren) says "accounts are now on Duke default" while its status is rollover and it has no source.
6. **Expired terms are still marked stable.** Cincinnati has termEnd 2026-11-01, status stable, and no source. Stark County (Unincorporated) has termEnd 2026-08-31 and status stable, with no supplier or rate.
7. **NOAC is contradicted.** CLAUDE.md says NOAC is 9.75¢ through about June 2027 and stable. The Toledo, Perrysburg, Maumee, and Oregon records say the NOAC contract expired 2026-05-31 and still show `currentRate` 9.75. Both can't be right.
8. **51 records are `confidence: high` with no `sourceUrl`.** Most are municipal utilities, plus Columbus, Dayton, Cincinnati, Toledo, and several SOPEC suburbs.
9. **102 records have both rates but a null `rateChange`.** The UI may compute this, so it's not wrong, but it's inconsistent.

Derived research files (`data/research/*.csv`, `merged_overlay.json`) still mention the deleted co-op. They are regenerated snapshots and append-only ledgers, so they were left as is.
