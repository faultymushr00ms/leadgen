# FORGE data fact review — 2026-12-13

Base: `claude/friendly-feynman-gnuwgi` (buf2P 3eff0c7 + the 2026-12-09 and 2026-12-12 fixes). No new data commits on any branch since 2026-12-08.
No web checks this run; findings come from internal contradictions and fixes made on earlier review branches that never reached this lineage.

## Fixed in this commit

| Zone(s) | Problem | Fix |
|---|---|---|
| Lancaster, Delaware (City), Pickerington, Heath / Newark, Marysville (sopec_columbus_suburbs); Licking County / Pataskala (remaining_ohio_markets) | Each record had the City of Columbus program rate (9.08¢ → 10.01¢, Jun 2026–Jun 2027). That program covers Columbus only. These six records had no source, and Lancaster's own notes said enrollment was unverified. | Rates, rate change, and term cleared. Status `verify`, confidence `low`. Takeaway and hook no longer state a rate. Removal notes logged. |
| Ohio Valley Electric Cooperative | No Ohio distribution co-op has this name. OVEC is a wholesale generator. (Removed on the 2026-12-03 branch, which was never merged here.) | Record deleted. Removal note logged. |
| The Frontier Power Company | Listed as a NW Ohio co-op (Wood/Sandusky/Hancock, Weston HQ). It is based in Coshocton. (2026-12-03 fix, not merged.) | Region, takeaway, hook, and notes corrected. Source set. |
| Hancock-Wood Electric Cooperative | Missing real co-op. Without a record, its territory isn't excluded from calls. | Record added (`municipal_blacklist`). |
| South Central Power, Midwest Energy & Communications, Frontier | `utilityParent` was null. The project convention for co-ops is Buckeye Power. | Set to Buckeye Power. |
| Cincinnati | Status `stable` and the "slight decrease" hook, but the fixed window ended 2026-11-01. | Status `verify`. Wording now says the window ended. |
| Dublin, Hilliard, Worthington, Reynoldsburg, New Albany, Bexley, Grandview Heights, Powell, Gahanna, Columbus, Grove City, Reading, Norwood | Status `pain_coming`, with hooks saying the rate "is going over 11¢ in June" or "next month." That increase took effect June 2026. Some also made unsourced claims that accounts "haven't locked in." | Status `pain_hit`. Takeaway and hook rewritten in past tense. Unsupported claims dropped. |
| Girard | Takeaway said accounts had been off the program "for 6 months" (the contract ended Dec 2025). | Wording no longer counts months. |

## Still open (not changed — needs a decision or a source)

- **Unsourced Ohio Edison price-to-compare "~9.38¢"**. Used in the Girard hook, the Carrollton and North Canton notes, and Niles. The figure has no source in the repo, and the Carrollton/North Canton "above Ohio Edison PTC" pitch depends on it.
- **Duke default "10.70¢"** (Mason, Blue Ash, Montgomery, and about 15 other Duke zones). Only the Montgomery notes cite it ("Duke PTC 10.7016¢ as of June 1, 2026", with no URL). It may be a residential PTC presented as the commercial default.
- **The six IOU/muni conflicts from 2026-12-12 are still unresolved**: Niles, Jackson, Painesville, Amherst, Grafton, Franklin, plus the Toledo muni record.
- **North Western Electric Cooperative (Bryan, OH)** appears to be missing from the co-op roster. The "Ohio Electric Co-ops — 2 Unconfirmed" placeholder still stands in for it. Confirm it against the ohioec.org roster before adding it.
- **Westerville** appears in both columbus_aep and sopec_columbus_suburbs. Both are muni records and they agree, so this is a duplicate, not wrong data.
- **Process:** about 25 review branches since October are unmerged, so each run re-finds the same errors. This commit re-applies the 2026-12-03 co-op and Cincinnati fixes. Merging the review branches into buf2P (or main) would stop the repeats.

Tests: 68 pass. The same 4 `tests/test_nightly_scan.py` failures as before this change (missing module, pre-existing).
