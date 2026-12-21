# FORGE data fact review: 2026-12-21

Scheduled review for non-factual data. No data files were changed in this pass.

## What changed since the last reviews

Nothing new has landed. `main` was last changed on 2026-11-02 (#14). The development branch named in CLAUDE.md, `claude/review-project-architecture-buf2P`, was last changed on 2026-12-15 (Fairlawn). The 2026-12-16 to 12-18 review stack (`claude/friendly-feynman-sqniio`) already covers that commit. The 12-19 and 12-20 reviews looked at `main` only.

## Main finding: the two data lines contradict each other

`buf2P` is 16 commits ahead of `main` and 32 commits behind it. The sourced fact-check work on `main` (#9, #12–#14) never reached `buf2P`, and neither did the review fixes built on it. Neither line is fully correct:

- **`main`** has the sourced NOPEC, Dynegy and city-page corrections. It lacks the 54 PUCO municipal utilities, the gas layer and the nightly scan.
- **`buf2P`**, with the review stack on top, has those additions. It still carries 35 zones whose utility, aggregation status, rate or supplier differ from a newer, sourced record on `main`.

Examples where the `buf2P` value is likely wrong:

| Zone | `buf2P` | `main` (sourced) |
|---|---|---|
| Canton | Ohio Edison | AEP Ohio |
| Middletown | AES Ohio, no aggregation, 10.691¢ | Duke Energy Ohio, Dynegy 9.29¢ |
| Findlay | Ohio Edison, no aggregation | AEP Ohio, Dynegy 9.96¢ |
| Marion | AEP Ohio, no aggregation | Ohio Edison, Dynegy 9.4¢ |
| Springfield (Clark) | AES Ohio, no aggregation | Ohio Edison, NOPEC 10.399¢ |
| Centerville, Vandalia, Miamisburg, Troy | no aggregation, AES default | Constellation aggregation 9.049¢ |
| Austintown Township | "Mahoning County Dynegy program" 10.59¢ | NOPEC member; `main` notes there is no Mahoning County Dynegy program |

Rows where `main` may be the line that is wrong: Liberty Center, Hamler, West Unity, Stryker, Archbold, Paulding and Barnesville. `buf2P` lists these as municipal utilities from the PUCO municipal list. `main` lists them as IOU territory with aggregation. Check them against the PUCO list before merging either way.

## Still open from earlier reviews

These items were reported before and are still not fixed on `main`:

- 48 zones have a `termEnd` in the past but still show `pain_coming` or `stable`.
- Austintown Township (`main`) stores 8.99¢ as current through June 2027. Its own source says that price was a 3-month introductory rate.
- Ada (`main`) is filed as a municipal utility but marked as AEP aggregation, with no source.
- High-confidence zones have no `sourceUrl`.

## Recommendation

Do one reconciliation merge before anything else: `main` into `buf2P` (or the reverse), resolving the 35 zones below one at a time. Then retire the backlog of about 32 unmerged `claude/friendly-feynman-*` branches. Daily runs on two diverged lines keep finding the same problems again.

## Full list: `buf2P` values that conflict with newer sourced `main` records

| File | Zone | Field | Dev line (buf2P + review stack) | main (sourced) | main verified |
|---|---|---|---|---|---|
| cincinnati_duke_suburbs | Loveland | currentRate | 9.07 | 10.36 | 2026-10-15 |
| cincinnati_duke_suburbs | Loveland | supplier | Dynegy | Direct Energy | 2026-10-15 |
| cincinnati_duke_suburbs | Pierce Township / Amelia | currentRate | — | 9.199 | 2026-10-15 |
| cincinnati_duke_suburbs | Pierce Township / Amelia | supplier | Dynegy | Archer Energy | 2026-10-15 |
| cincinnati_duke_suburbs | Waynesville | utility | Duke Energy Ohio | AES Ohio | 2026-10-15 |
| cincinnati_duke_suburbs | Waynesville | currentRate | 9.14 | 9.79 | 2026-10-15 |
| cleveland_cuyahoga | Cleveland | currentRate | 9.236 | 10.457 | 2026-10-22 |
| cleveland_cuyahoga | Cleveland | supplier | Constellation | AEP Energy (SOPEC) | 2026-10-22 |
| cleveland_cuyahoga | Lakewood | currentRate | — | 10.599 | 2026-10-21 |
| cleveland_cuyahoga | Lakewood | supplier | Dynegy | NOPEC / NextEra Energy Services | 2026-10-21 |
| dayton_aes_suburbs | Centerville | utility | AES Ohio (Dayton P&L) | AES Ohio | 2026-10-15 |
| dayton_aes_suburbs | Centerville | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| dayton_aes_suburbs | Centerville | currentRate | 10.691 | 9.049 | 2026-10-15 |
| dayton_aes_suburbs | Centerville | supplier | — | Constellation | 2026-10-15 |
| dayton_aes_suburbs | Miamisburg | utility | AES Ohio (Dayton P&L) | AES Ohio | 2026-10-15 |
| dayton_aes_suburbs | Miamisburg | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| dayton_aes_suburbs | Miamisburg | currentRate | 10.691 | 9.049 | 2026-10-15 |
| dayton_aes_suburbs | Miamisburg | supplier | — | Constellation | 2026-10-15 |
| dayton_aes_suburbs | Springfield | utility | AES Ohio (Dayton P&L) | Ohio Edison | 2026-10-22 |
| dayton_aes_suburbs | Springfield | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-22 |
| dayton_aes_suburbs | Springfield | currentRate | 10.691 | 10.399 | 2026-10-22 |
| dayton_aes_suburbs | Springfield | supplier | — | NOPEC / NextEra Energy Services | 2026-10-22 |
| dayton_aes_suburbs | Vandalia | utility | AES Ohio (Dayton P&L) | AES Ohio | 2026-10-15 |
| dayton_aes_suburbs | Vandalia | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| dayton_aes_suburbs | Vandalia | currentRate | 10.691 | 9.049 | 2026-10-15 |
| dayton_aes_suburbs | Vandalia | supplier | — | Constellation | 2026-10-15 |
| dayton_sw_ohio | Fairborn | utility | AES Ohio | address-dependent | 2026-10-15 |
| dayton_sw_ohio | Fairborn | currentRate | 9.04 | 9.049 | 2026-10-15 |
| dayton_sw_ohio | Kettering | aggregationStatus | address_dependent | confirmed_active_aggregation | 2026-10-15 |
| dayton_sw_ohio | Kettering | currentRate | — | 9.049 | 2026-10-15 |
| dayton_sw_ohio | Kettering | supplier | SOPEC (partial) | Constellation | 2026-10-15 |
| dayton_sw_ohio | Middletown | utility | AES Ohio | Duke Energy Ohio | 2026-10-15 |
| dayton_sw_ohio | Middletown | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| dayton_sw_ohio | Middletown | currentRate | 10.691 | 9.29 | 2026-10-15 |
| dayton_sw_ohio | Middletown | supplier | — | Dynegy | 2026-10-15 |
| dayton_sw_ohio | Troy | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| dayton_sw_ohio | Troy | currentRate | — | 9.049 | 2026-10-15 |
| dayton_sw_ohio | Troy | supplier | — | Constellation | 2026-10-15 |
| ne_ohio_firstenergy | Canton | utility | Ohio Edison | AEP Ohio | 2026-10-15 |
| ne_ohio_firstenergy | Plain Township | utility | Ohio Edison | AEP Ohio | 2026-10-22 |
| ne_ohio_firstenergy | Plain Township | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-22 |
| ne_ohio_firstenergy | Plain Township | currentRate | 9.38 | — | 2026-10-22 |
| ne_ohio_firstenergy | Plain Township | supplier | — | NOPEC / NextEra Energy Services | 2026-10-22 |
| nw_central_ohio | Bellefontaine | utility | AEP Ohio | AES Ohio | 2026-10-15 |
| nw_central_ohio | Bellefontaine | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| nw_central_ohio | Bellefontaine | currentRate | 9.94 | 9.08 | 2026-10-15 |
| nw_central_ohio | Bellefontaine | supplier | — | Dynegy | 2026-10-15 |
| nw_central_ohio | Findlay | utility | Ohio Edison / FirstEnergy | AEP Ohio | 2026-10-15 |
| nw_central_ohio | Findlay | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| nw_central_ohio | Findlay | currentRate | 9.38 | 9.96 | 2026-10-15 |
| nw_central_ohio | Findlay | supplier | — | Dynegy | 2026-10-15 |
| nw_central_ohio | Fostoria | utility | Ohio Edison / Toledo Edison | AEP Ohio | 2026-10-15 |
| nw_central_ohio | Fostoria | aggregationStatus | address_dependent | confirmed_active_aggregation | 2026-10-15 |
| nw_central_ohio | Fostoria | currentRate | — | 10.59 | 2026-10-15 |
| nw_central_ohio | Fostoria | supplier | — | Dynegy | 2026-10-15 |
| nw_central_ohio | Marion | utility | AEP Ohio | Ohio Edison | 2026-10-15 |
| nw_central_ohio | Marion | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| nw_central_ohio | Marion | currentRate | 9.94 | 9.4 | 2026-10-15 |
| nw_central_ohio | Marion | supplier | — | Dynegy | 2026-10-15 |
| nw_central_ohio | Tiffin | utility | Ohio Edison | AEP Ohio | 2026-10-22 |
| nw_central_ohio | Tiffin | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-22 |
| nw_central_ohio | Tiffin | currentRate | 9.38 | — | 2026-10-22 |
| nw_central_ohio | Tiffin | supplier | — | NOPEC / NextEra Energy Services | 2026-10-22 |
| nw_central_ohio | Washington Court House | utility | AEP Ohio | AES Ohio | 2026-10-15 |
| nw_central_ohio | Washington Court House | aggregationStatus | no_aggregation_verified | confirmed_active_aggregation | 2026-10-15 |
| nw_central_ohio | Washington Court House | currentRate | 9.94 | 10.29 | 2026-10-15 |
| nw_central_ohio | Washington Court House | supplier | — | Dynegy | 2026-10-15 |
| ohio_municipal_utilities | Archbold | utility | Archbold Municipal Electric | Toledo Edison | 2026-10-15 |
| ohio_municipal_utilities | Archbold | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | Archbold | currentRate | — | 9.03 | 2026-10-15 |
| ohio_municipal_utilities | Archbold | supplier | Municipal (exempt from retail choice) | Dynegy | 2026-10-15 |
| ohio_municipal_utilities | Barnesville | utility | Barnesville Municipal Electric | AEP Ohio | 2026-10-15 |
| ohio_municipal_utilities | Barnesville | aggregationStatus | municipal_utility | no_aggregation_verified | 2026-10-15 |
| ohio_municipal_utilities | Barnesville | supplier | Municipal (exempt from retail choice) | — | 2026-10-15 |
| ohio_municipal_utilities | Hamler | utility | Hamler Municipal Electric | Toledo Edison | 2026-10-15 |
| ohio_municipal_utilities | Hamler | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | Hamler | supplier | Municipal (exempt from retail choice) | Dynegy | 2026-10-15 |
| ohio_municipal_utilities | Liberty Center | utility | Liberty Center Municipal Electric | Toledo Edison | 2026-10-15 |
| ohio_municipal_utilities | Liberty Center | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | Liberty Center | supplier | Municipal (exempt from retail choice) | Dynegy | 2026-10-15 |
| ohio_municipal_utilities | Paulding | utility | Paulding Municipal Electric | AEP Ohio | 2026-10-15 |
| ohio_municipal_utilities | Paulding | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | Paulding | currentRate | — | 9.7 | 2026-10-15 |
| ohio_municipal_utilities | Paulding | supplier | Municipal (exempt from retail choice) | Palmer Energy | 2026-10-15 |
| ohio_municipal_utilities | Stryker | utility | Stryker Municipal Electric | Toledo Edison | 2026-10-15 |
| ohio_municipal_utilities | Stryker | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | Stryker | supplier | Municipal (exempt from retail choice) | Dynegy | 2026-10-15 |
| ohio_municipal_utilities | West Unity | utility | West Unity Municipal Electric | Toledo Edison | 2026-10-15 |
| ohio_municipal_utilities | West Unity | aggregationStatus | municipal_utility | confirmed_active_aggregation | 2026-10-15 |
| ohio_municipal_utilities | West Unity | supplier | Municipal (exempt from retail choice) | Dynegy | 2026-10-15 |
| sopec_columbus_suburbs | Reynoldsburg | currentRate | 11.162 | 10.499 | 2026-10-22 |
| sopec_columbus_suburbs | Reynoldsburg | supplier | AEP Energy / SOPEC | NOPEC / NextEra Energy Services | 2026-10-22 |
| sopec_columbus_suburbs | Worthington | currentRate | 11.162 | 10.69 | 2026-10-15 |
| sopec_columbus_suburbs | Worthington | supplier | AEP Energy / SOPEC | Direct Energy | 2026-10-15 |
| youngstown_warren | Austintown Township | currentRate | 10.59 | 8.99 | 2026-10-22 |
| youngstown_warren | Austintown Township | supplier | Dynegy | NOPEC / NextEra Energy Services | 2026-10-22 |
| youngstown_warren | Coitsville Township | currentRate | 10.59 | 10.399 | 2026-10-22 |
| youngstown_warren | Coitsville Township | supplier | Dynegy Energy Services | NOPEC / NextEra Energy Services | 2026-10-22 |
| youngstown_warren | Jackson Township (Mahoning) | currentRate | 10.59 | 10.399 | 2026-10-22 |
| youngstown_warren | Jackson Township (Mahoning) | supplier | Dynegy Energy Services | NOPEC / NextEra Energy Services | 2026-10-22 |
| youngstown_warren | Springfield Township (Mahoning) | currentRate | 10.59 | 10.399 | 2026-10-22 |
| youngstown_warren | Springfield Township (Mahoning) | supplier | Dynegy Energy Services | NOPEC / NextEra Energy Services | 2026-10-22 |
| youngstown_warren | Warren City | currentRate | 9.38 | 10.399 | 2026-10-22 |
