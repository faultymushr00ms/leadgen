# FORGE factual review: 2026-12-02

This was a scheduled check of the 20 region files (427 zones) for information that is not factual. Records were compared against each other, against the research files, and against web sources where search worked. ohioec.org could not be fetched in this session.

## Fixed in this pass (each logged in `data/history/removal_notes.jsonl`)

| Zone | Change | Evidence |
|---|---|---|
| Ohio Valley Electric Cooperative | Record deleted | No retail co-op by this name exists. The name matches Ohio Valley Electric Corporation (OVEC), a generation company in Piketon. The 2026-10-14 sweep (`forge_corrected_dataset.csv`) had already flagged it as "NOT on OREC list". |
| The Frontier Power Company | Headquarters, counties and region corrected | The record placed it in Wood/Sandusky/Hancock with headquarters near Weston. It is headquartered at 770 S. Second St., Coshocton, and serves Coshocton, southern Tuscarawas and nearby counties. |
| Hancock-Wood Electric, North Western Electric | Records added | Both are on the OREC roster named in the 2026-10-14 sweep. Hancock-Wood's headquarters is North Baltimore. |
| Co-op placeholder | Count corrected (now "1 Unconfirmed") | OREC lists 25 co-ops serving Ohio, and the file now names 24. |
| Sharonville | `rateChange` 42.9 cleared | The record's own prior (9.39¢) and the WGL price (10.276¢) give about +9.4%. |
| Washington Township (Wood) | `rateChange` 13.0 cleared | This is the NOAC 8.63→9.75 change copied onto a zone that has no current rate. |

## Flagged, not changed (need a source or a decision)

1. **CLAUDE.md says NOAC is "9.75¢ through ~June 2027. Stable."** Toledo's NOAC page says Dynegy at 9.75¢ ran **through May 2026**, and the data files agree. CLAUDE.md is out of date. No renewal price was found.
2. **Some `currentRate` values are past their `termEnd` (34 zones).** These include all 11 NOAC zones, Akron and Green (June 2026), Dayton, Riverside, Youngstown (June 2026), Girard (Dec 2025), Cincinnati (Nov 1, 2026) and 13 Duke suburbs. The app still shows these prices as current. They are genuine history, but they should move to `previousRate` once successor terms are sourced.
3. **Dayton** lists supplier "SOPEC" with no `sourceUrl`, `previousRate` null and `rateChange` 22.7. The 22.7% is the 8.71→10.691 change, which does not match the stored fields. The SOPEC attribution has no source.
4. **Duke default 10.70¢ is stale for 14 `no_aggregation` Duke zones** (Mason, Blue Ash, …). The sourced Duke Price to Compare is 10.49¢ for October 2026 (`price_to_compare.json`). These zones have no `sourceUrl`, and their status is still `pain_coming`.
5. **83 zones have a `currentRate` with no `sourceUrl`.** Most are Duke/AES/AEP default-rate zones and eastern Ohio AEP markets (10.19 / 11.262 / 11.462).
6. **79 zones still have `status: pain_coming`** for increases that took effect June 2026. They should become `pain_hit`.
7. **14 notes still say "NOPEC standard rate rising June 2026"** in future tense.
8. **Unsourced sales commentary in notes** reads like fact, for example "High RCE potential", "focus on industrial-class accounts", "underserved territory" and corporate-campus claims. Many Cuyahoga/Trumbull notes also give "~" employment or account counts with no source.
9. **Toledo notes** say "New NOAC contract terms being finalized". No source was found.
10. **Girard notes** say "accounts likely defaulted…" and "unconfirmed as of June 2026". This is speculation, and the takeaway has since been updated.
11. **8 co-ops use `futureUse: address_check`**. CLAUDE.md says co-ops use `municipal_blacklist`. This is a rule mismatch, not a factual error.
