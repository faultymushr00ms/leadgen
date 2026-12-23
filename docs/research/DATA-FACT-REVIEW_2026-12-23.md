<!-- docs/research/DATA-FACT-REVIEW_2026-12-23.md -->

# FORGE data fact review, 2026-12-23

Scope: 427 electric zones in `data/regions/`, 29 gas zones in `data/gas/`, the merged research the app overlays on them, and the reference prices.
Method: compared every stored zone with what `/api/zones` displays, then checked the largest conflicts against outside sources.
Review only. No zone, history or app file was changed. Most zones were not individually re-verified; 149 have no `sourceUrl`.

Most checks used search-result extracts, because the city, AMP and co-op sites are blocked from this environment. The NOAC FAQ was read in full.

## Wrong: contradicted by a source

| Record | FORGE says | Source says |
|---|---|---|
| NOAC, 10 zones (Toledo, Perrysburg, Maumee, Sylvania, Oregon, Rossford, Northwood, Waterville, Holland, Lucas County Unincorporated) | 9.75¢ expired May 31, 2026, status `rollover`, "lost protection" | Dynegy 9.86¢ fixed through the June 2028 billing period ([NOAC FAQ, June 5, 2026](https://s3.us-east-2.amazonaws.com/ottawahills-new/documents/NOAC-Elec-Agg-Program-FAQs-6-5-26-Final.pdf)). `CLAUDE.md` is also out of date (9.75¢ to June 2027). |
| Jackson (Jackson County) | AEP Ohio, eligible for competitive supply, 10.19¢ | City-owned electric: [APPA directory](https://www.publicpower.org/public-power-ohio) and [city utility page](https://jacksonohio.us/utility/index.html). Retail choice does not apply to city electric accounts. The app still shows an AEP business default. |
| Niles | Ohio Edison, ask for the supplier | City-owned electric, about 11,000 customers ([AMP](https://www.amppartners.org/news/member-spotlight/niles-ohio/)). `/weekly` lists it under avoid, but its displayed hook still says to ask about the Ohio Edison bill. |
| Wilmington | AEP Ohio, AEP default price | AES Ohio ([city aggregation page](https://wilmingtonohio.gov/utility-aggregation-programs)). |
| Hilliard | SOPEC / AEP Energy 11.162¢ to May 2027 | Dynegy 9.59¢ program ended September 2026 ([city](https://hilliardohio.gov/electric-aggregation-program-to-renew-in-september/)). The card is right; the stored zone is not. |
| Cincinnati | 10.44¢, ended November 2026 (stored zone and card) | 10.67¢ from November 2026 to May 2027 per the [city](https://www.cincinnati-oh.gov/oes/buildings-and-energy/aggregation-program/), June 2027 per [Dynegy](https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/cincinnati). |
| Toledo-area gas, all 8 zones | Dominion Energy Ohio; NOAC has no gas program | Columbia Gas of Ohio; NOAC has run a gas program ([NOAC gas FAQ, May 2024](https://www.hollandohio.com/wp-content/uploads/2024/05/NOAC-Gas-Agg-Program-Restart-FAQs-5-1-24-final.pdf)). Its status today was not confirmed. |
| Medina gas | Dominion Energy Ohio | Columbia Gas of Ohio ([2024 Medina program notice](https://www.constellation.com/content/dam/constellation/Governmental%20Aggregation/Ohio/Medina_COH_Toolkit_2024.pdf)). |
| "Dominion Energy Ohio" elsewhere in the gas files | Current utility name | Renamed Enbridge Gas Ohio after the March 2024 sale ([Dominion](https://www.dominionenergy.com/ohio/enbridge-update)). |

## Weekly page: false rollover alerts

`/weekly` lists 26 zones as rollover alerts. FORGE's own research card shows an active program with a term running into 2027 or 2028 for all 26. `_compute_weekly` in `app.py` buckets on the stored `status`, not the research card.

NOAC (10 above) plus Whitehouse, Mariemont, Dayton, Riverside, Akron, Green, Anderson Township, Clearcreek Township, Colerain Township, Deer Park, Delhi Township, Fairfield, Forest Park, Hamilton Township (Warren), Liberty Township (Butler Co), Springdale.

Except for the NOAC zones, the newer terms come from the research file and were not rechecked here.

The same function reads only full dates. It ignores month-only terms such as `2026-12`, so none of the December expirations below appear as timing windows.

## About to be out of date

- 58 cards carry a term ending December 2026.
- Miami Valley (MVCC) moves from 9.049¢ to Dynegy 11.53¢ through December 2029 ([Register Herald](https://www.registerherald.com/2026/11/05/20-communities-securing-fixed-electricity-rate-through-2029/)). The research file has 11.53¢ for most of these towns, starting December 2026; local notices say January 2027. Oakwood has no next rate on file.
- Residential Price to Compare for Ohio Edison, Illuminating, Toledo Edison and AEP Ohio is dated through December 31, 2026. January figures were not found.
- Duke's 10.49¢ is dated through October 31, 2026. Later listings still show 10.49¢, but their end dates disagree.

## Contradicted inside FORGE, not checked outside

- Bexley: stored as active SOPEC 11.162¢; the research file says the program is paused.
- Medina City: stored 9.5¢, card 9.65¢. Grandview Heights: stored 11.162¢, card 10.79¢.
- Beavercreek, Huber Heights, Urbana, Kenwood / Symmes Township, Miami Township (Hamilton), Mount Healthy, St. Bernard: stored as no aggregation; cards show active programs.
- Liberty Township (Butler County) exists twice: 9.37¢ expired, and 10.099¢ to July 2027.
- Gas notes repeat old electric facts: Cleveland "Constellation rollover" (electric file: SOPEC to July 2027), Lakewood independent of NOPEC (electric file: NOPEC), Youngstown 7.99¢ (city letter on file: 9.97¢).
- Dublin, Marysville and Pickerington: stored rates have no source, and the card says to call.
- Defiance 8.53¢, Sandusky 9.99¢, Ashland 9.61¢ and Salem 9.79¢: rates stored on zones with no aggregation and no source.

## Doubtful, needs a call or a roster

- "Ohio Valley Electric Cooperative": no source found that it exists. Buckeye Rural Electric covers those counties.
- The co-op file has a "2 Unconfirmed" placeholder. Hancock-Wood Electric and North Western Electric are absent and are the likely names; check the ohioec.org roster.
- Port Clinton: stored as Ohio Edison. Search results supported that, so no change is suggested.

## Suggested order

1. Move Jackson and Niles to `municipal_utility`.
2. Correct the NOAC zones and Toledo gas.
3. Make `/weekly` use the research card and accept month-only dates.
4. Correct Wilmington, Hilliard and Cincinnati.
5. Refresh Price to Compare after January 1, then the December expirations.
