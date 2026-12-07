# Fact review — 2026-12-07

Scheduled review of `data/regions/*.json` for non-factual content.

## Corrected

| Zone | Change | Basis |
|---|---|---|
| Ohio Valley Electric Cooperative | Record removed | Not on the Ohio Electric Cooperatives roster, as flagged in the 2026-10-14 research pass. OVEC is a generation corporation in Piketon. Co-op service around Jackson comes from Buckeye Rural Electric. |
| The Frontier Power Company | HQ, region, counties, hook | HQ is Coshocton. Members are mostly in Coshocton and Tuscarawas counties. The record said Weston, in Wood/Sandusky/Hancock. |
| Tri-County Rural Electric | HQ and counties | HQ is Malinta. It serves Fulton, Henry, Lucas, Putnam and Wood counties. The record said Defiance, in Defiance/Williams. |
| Firelands Electric | HQ | New London, not Norwalk. |
| Lorain-Medina Rural Electric | HQ | Wellington, with OEC reporting a newer office in Spencer. The record said Oberlin. |
| Sharonville | `rateChange` 42.9 removed | No current rate is stored, and no rate pair gives 42.9%. |
| Washington Township (Wood) | `rateChange` 13.0 removed | This value was copied from the NOAC template and there is no current rate. |
| Cincinnati | `status` stable → rollover; takeaway, hook and notes | `termEnd` 2026-11-01 has passed, but the text still described the program in the present tense. |

Removal notes were appended to `data/history/removal_notes.jsonl`. Genuine past rates were not touched.

## Flagged for field verification (not changed)

- **Dayton**: The `supplier` is "SOPEC" and the notes describe a SOPEC contract "repricing to 10.691¢". The takeaway and hook say accounts are on AES Ohio standard supply "with no contract". Both cannot be true, so confirm which one applies before using the hook. `currentRate` still holds the expired 8.71¢, and `rateChange` 22.7 has no `previousRate`.
- **Stark County (Unincorporated / Remaining)**: `aggregationStatus` is `no_aggregation_verified`, but the record carries term dates 2025-08-01 → 2026-08-31 and status `stable`.
- **Co-op roster**: North Western Electric, Hancock-Wood Electric and Midwest Electric (St. Marys) are Ohio co-ops that are still missing. Six co-ops use `futureUse: address_check` instead of `municipal_blacklist`.
- **Dec 2026 terms**: Several AES-area zones (Fairborn, Troy, Kettering, Centerville, Vandalia, Miamisburg) and county zones in `merged_confirmed` have terms ending this month. Their status is `pain_coming`, so recheck them in January.
- **83 zones store a rate with no `sourceUrl`.** Examples are Columbus, Gahanna, Grove City, Dayton, Reading, Norwood, the eastern Ohio AEP zones, and several Duke suburbs at a flat 10.7¢.
