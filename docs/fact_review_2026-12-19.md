# FORGE data fact review — 2026-12-19

Scheduled review of `data/regions/*.json` (427 zones, 19 files) for non-factual or no-longer-true content. Checks were internal consistency and dates only; no external sources were fetched in this pass.

## Fixed in this pass

| Zone | Field | Action | Why |
|---|---|---|---|
| Sharonville (cincinnati_duke) | rateChange | removed (null) | Stored percent contradicts the record's own prior rate and the announced WGL rate; no current rate is stored. |
| Washington Township (Wood) (toledo_lucas_noac) | rateChange | removed (null) | Stored percent contradicts the record's own prior rate and the announced Dynegy rate; no current rate is stored. |

Removal notes were appended to `data/history/removal_notes.jsonl`, without the removed values. The Hotspots Δ% column computes from current and previous rates, so these values only affected the edit form and exports.

## Needs a human or a sourced re-check (not changed)

**Stale status or timing language (claims that are no longer true as of today)**
- **Cincinnati**: `status: stable`, but `termEnd` is 2026-11-01 and the record was last verified 2026-06-01. Supply after November is unknown, so it is not established as stable.
- **South Lebanon** and **Monroe**: the hooks say "worth a call in the fall" and the takeaway says "renewal watch Q4 2026". The term ends 2026-12-31. South Lebanon's "1.61¢ below Duke PTC" has no PTC source on the record.
- **Reading, Norwood, Columbus, Gahanna, Grove City, Dublin, Hilliard, Bexley, Grandview Heights, Licking County / Pataskala**: `pain_coming` with hooks like "is moving…", but the new term started in June or July 2026. That pain has already arrived, and most of these were last verified on or before 2026-06-01.
- **Stark County (Unincorporated / Remaining)**: `no_aggregation_verified` and "No county-wide program", yet it carries term dates 2025-08-01 → 2026-08-31 and `status: stable`. The term dates have no source.

**Fields that conflict within a record**
- **Dayton**: `currentRate` 8.71 is the expired aggregation price, `previousRate` is null, and `rateChange` 22.7 refers to an AES default (10.691) that isn't stored. `sourceUrl` is null while `confidence` is high. The supplier is listed as SOPEC, which needs confirming.
- **Riverside**: the same pattern. It is high confidence with no source, and the expired SOPEC rate is stored as current.
- **Norwood**: the takeaway cites a 7.03¢ prior that isn't stored, and `rateChange` 55.8 depends on the 6.67¢ prior. Last verified 2026-06-01, no source.

**Sourcing gaps**
- 51 zones are `confidence: high` with no `sourceUrl`. They include Columbus, Gahanna, Grove City, Westerville, Cincinnati, Sharonville, Dayton, Riverside, Toledo, Perrysburg, Maumee, Dublin, Hilliard, Bexley, Grandview Heights, Medina County, and most of the municipal utilities.
- 134 zones store a rate or supplier with no `sourceUrl`. They are concentrated in `cincinnati_duke_suburbs`, `eastern_ohio_aep` and `columbus_aep`.
- 168 zones were last verified more than 6 months ago (before 2026-06-19). The largest groups are cincinnati_duke_suburbs (45), municipal utilities (33) and co-ops (24).
- **Westerville** has no `lastVerified`.

**Schema or classification oddities**
- **Co-ops**: `supplier` is set to "Buckeye Power Inc." on all 24 co-op records. Buckeye is the wholesale G&T, not a retail aggregation supplier. Seven co-ops use `futureUse: address_check` instead of `municipal_blacklist`.
- **Municipal utilities**: `supplier` holds a descriptive string ("Municipal (exempt from retail choice)") instead of null.
- **Status and aggregation values**: `status` values `pricing_updated` (102 zones) and `rollover` (34), and `aggregationStatus: unresolved` (2), are outside the schema documented in CLAUDE.md. CLAUDE.md should document them, or the records should be mapped to documented values.
