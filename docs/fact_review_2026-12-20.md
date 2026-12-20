# FORGE data fact review: 2026-12-20

This is a scheduled review of `data/regions/*.json` on `main`. After this pass there are 426 zones in 19 files. `main` has not changed since 2026-11-02 (#14), so this pass looked for problems the 2026-12-19 review did not list.

## Fixed in this pass

| Zone | Field | Action | Why |
|---|---|---|---|
| Ohio Valley Electric Cooperative | whole record | deleted | No Ohio distribution co-op has this name. The counties it claimed (Jackson, Gallia, Vinton, Ross, Pike, Scioto) are served by other Buckeye Power members, such as Buckeye Rural Electric and South Central Power. |
| The Frontier Power Company | region, takeaway, hook, notes | corrected | Frontier Power is based in Coshocton, in east-central Ohio. The record placed it in NW Ohio (Wood, Sandusky, Hancock, "Weston") and said it overlaps Toledo Edison. |

Removal notes were appended to `data/history/removal_notes.jsonl`, without the removed values. The test zone counts went from 427 to 426.

## Needs a human or a sourced re-check (not changed)

- **Co-op roster gaps**: Hancock-Wood Electric Cooperative (North Baltimore) and North Western Electric Cooperative (Bryan) have no records. They are probably the "2 unconfirmed" co-ops in the placeholder record `Ohio Electric Co-ops — 2 Unconfirmed`. That placeholder's count ("23 are identified") is now wrong, and it should be replaced by the two real records.
- **Ada** (`ohio_municipal_utilities`): the record is filed as a municipal utility but marked `confirmed_active_aggregation` on AEP Ohio with Dynegy at 9.45¢. It has no source, `currentRate` is null even though the takeaway gives the rate, and `status` is `pain_coming`. Ada is believed to be an AMP municipal-electric community, so check whether it is exempt before anyone calls there.
- **Mentor-on-the-Lake** is a Lake County city but is filed in `nopec_lorain_summit_portage`.
- **Ending this month**: 40+ zones (Dayton-area suburbs, many county programs in `merged_confirmed`, Monroe, Ada) have `termEnd: 2026-12` and `pain_coming`/`stable`. Their status and hooks need updating once January renewals are known.
- The 2026-12-19 items still apply: Cincinnati (stable, but its term ended Nov 1), Stark County (unsourced term dates), Dayton and Riverside (expired rate stored as current), 51 high-confidence zones with no source, and undocumented status values.

## Process note

About 30 `claude/friendly-feynman-*` review branches from earlier runs are unmerged. Several already fix items above, for example `-njx6ac` (co-op roster, Frontier Power) and `-sqniio` (the 19-commit stack). Each daily run starts from the same `main` and finds the same problems again. Merging or closing that backlog would stop the repeats.
