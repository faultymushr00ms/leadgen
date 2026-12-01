# FORGE data fact review — 2026-12-01

Scope: 427 zones in `data/regions/*.json`. Checked for internal contradictions,
stale time-bound claims, and claims that contradict public sources found by search.
City and SOPEC sites could not be opened from this session (network policy), so
search-only findings are flagged here, not written to the zone files.

## Fixed (provably wrong from the record itself)

| Zone | Field | Why |
|---|---|---|
| Sharonville (cincinnati_duke) | rateChange | Stored percent did not match the zone's own prior and newly selected rates; the Hotspots table displays the stored value because currentRate is null. |
| Washington Township (Wood) (toledo_lucas_noac) | rateChange | Same issue: stored percent did not match the zone's own figures. |
| Stark County (Unincorporated / Remaining) | termStart, termEnd | Term dates on a record that says there is no county-wide program. Unsourced. |

One-line removal notes are in `data/history/removal_notes.jsonl`.

## Needs a decision (contradicted or stale; not changed)

1. **Hilliard — likely wrong program.** File: SOPEC green 11.162¢, pain_coming, unsourced (lastVerified 2026-05-01).
   City news and Dynegy's community page (search results) say Hilliard's program was Dynegy (contracted 2023)
   and ended in September 2026, with accounts returning to AEP Ohio default supply.
2. **Gahanna — supplier/attribution doubtful.** File says "AEP Energy / SOPEC". The city's own program is
   "Gahanna Energy Plus CCA" at 9.756¢ for June 2025–June 2026. No source found for 11.162¢ or SOPEC membership.
3. **Dublin, Bexley, Grandview Heights — SOPEC membership unsourced.** All carry the same seeded
   9.756¢ → 11.162¢ figures with sourceUrl null and lastVerified 2026-05-01. A search found no Dublin aggregation program at all.
4. **Licking County / Pataskala, Pickerington, Marysville** carry Columbus's own program numbers (9.08¢ → 10.01¢)
   with no source. Clean Energy Columbus covers the City of Columbus only.
5. **Dayton is self-contradictory.** currentRate 8.71 while the takeaway says accounts are now on standard supply;
   previousRate null; sourceUrl null. AES Ohio's June 2026–May 2027 residential price to compare is cited as 10.86¢
   by the City of Troy and electricityplans.com, not the 10.691¢ in the file (and in CLAUDE.md).
   "Biggest rate shock in the state" conflicts with Norwood (+55.8%) and Reading (+56.6%) in the same dataset.
6. **Stale "pain_coming" / future-tense hooks.** Increases dated June 2026 are still written as upcoming
   ("going over 11¢ in June", "before it hits") on Columbus, Gahanna, Dublin, Hilliard, Bexley, Grandview Heights,
   Licking County / Pataskala, Reading, Norwood. Those dates have passed.
7. **Cincinnati.** termEnd 2026-11-01 has passed; still `stable` at 10.44¢ with lastVerified 2026-06-01.
8. **Worthington.** previousRate 11.162 but notes say the earlier recorded rate was 9.756¢.
9. **Co-op futureUse.** 8 co-ops use `address_check`; CLAUDE.md says co-ops use `municipal_blacklist`.
   CLAUDE.md also says 25 co-ops; the file has 24.
10. **December 2026 term ends (≈40 zones, MVCC/Dynegy county programs)** end this month. Their announced
    successor rates should be checked once new terms start.

## Sources (search results, not opened)
- https://hilliardohio.gov/electric-aggregation-program-to-renew-in-september/
- https://dynegy.com/municipal-aggregation/communities-we-serve/ohio/Hilliard
- https://gahanna.gov/594/Gahanna-Energy-Plus-CCA
- https://www.troyohio.gov/aggregation
- https://electricityplans.com/ohio/utilities/dayton-power-light/
- https://www.sopec-oh.gov/rates/dayton
