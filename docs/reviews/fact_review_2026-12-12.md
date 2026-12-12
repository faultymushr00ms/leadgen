# FORGE data fact review — 2026-12-12

Branch reviewed: `claude/review-project-architecture-buf2P` (latest 3eff0c7, 2026-12-08) plus the 2026-12-09 fix a05e90f.
No new data commits since the 2026-12-09 review. Web checks were not possible this run
(daytonohio.gov is outside the session's allowed network domains), so this pass relied on
internal contradictions and sources already recorded in the repo's history.

## Fixed in this commit

| Zone | Problem | Fix |
|---|---|---|
| Dayton (dayton_sw_ohio) | Takeaway/hook said the aggregation expired June 30 and accounts are on AES standard supply with no contract. The record's own notes said it reprices to 10.691¢, and the 2026-11-19 research record (daytonohio.gov/155) shows SOPEC/AEP Energy renewed at 10.691¢ green / 10.576¢ brown, June 2026–May 2027. | Current 10.691¢, previous 8.71¢ (superseded term logged in `data/history/superseded.jsonl`), status `pain_hit`, sourceUrl set. |
| Stark County (Unincorporated / Remaining) | Status `pain_coming` with a term that ended 2026-08-31; currentRate 9.77¢ was described as an "average" across Ohio Edison and AEP — not a rate anyone pays, unsourced. | Rate and term cleared, status `verify`. |

## Needs a decision (zone-level conflicts, not changed)

These IOU/aggregation records contradict PUCO-sourced municipal-utility records for the same city.
Selling competitive supply to a municipal-utility customer is not possible, so the IOU record
may send calls to ineligible accounts. Some cities have IOU-served edges (e.g., townships), so
these were left for review rather than deleted unattended.

| City | Conflicting record | Muni record |
|---|---|---|
| Niles | ne_ohio_firstenergy: Ohio Edison, 9.38¢, "price-to-compare is the play" (unsourced) | Niles Municipal Electric (PUCO list); the gas record also says electric is muni |
| Jackson | eastern_ohio_aep: AEP Ohio 9.94¢, "eligible for competitive supply" (unsourced) | Jackson Municipal Electric (PUCO list) |
| Painesville | nopec_lorain_summit_portage: NOPEC 9.999¢ on Ohio Edison (unsourced) | Painesville Municipal Electric (PUCO list) |
| Amherst | nopec_lorain_summit_portage: NOPEC 9.999¢ on Ohio Edison (unsourced) | Amherst Municipal Electric (PUCO list) |
| Grafton | nopec_lorain_summit_portage: NOPEC 9.999¢ on Ohio Edison (unsourced) | Grafton Municipal Electric (PUCO list) |
| Franklin (Warren Co.) | dayton_aes_suburbs: AES Ohio 10.691¢, "no confirmed aggregation" (unsourced) | cincinnati_duke_suburbs: Duke, Constellation 9.268¢ to Nov 2028, sourced to franklinohio.org, explicitly "not AES Ohio" |
| Toledo | ohio_municipal_utilities lists Toledo as a muni "exempt from retail choice"; Toledo is the NOAC/Toledo Edison anchor | — the muni record's notes overstate it; its own takeaway says "verify by address" |

## Other observations
- 200+ `confirmed_active_aggregation` zones have `sourceUrl: null`.
- Branch lineage: buf2P and main have diverged; ~25 earlier review branches (Oct–Dec) are unmerged, so earlier fixes (including the Dayton correction from 2026-10-30 and 2026-11-19) never reached buf2P.
- 4 tests in `tests/test_nightly_scan.py` fail on buf2P before and after this change (pre-existing).
