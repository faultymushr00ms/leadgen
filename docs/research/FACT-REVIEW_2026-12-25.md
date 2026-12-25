# Fact review, 2026-12-25

Scope: 427 electric zones, 29 gas zones, and the market facts in CLAUDE.md.
Method: compared each electric zone with `data/research/investigation_queue.csv`
(October 2026 research) and ran web searches on the largest conflicts. Pages could
not be opened directly (network policy blocked palmerenergy.com, energyalliances.com,
ohioec.org and dynegy.com), so web findings below come from search results and
should be opened before editing. No data values were changed.

## 1. Weekly page rollover list is wrong

All 26 zones in the Weekly page's rollover list have an active program in the
October research. The list is built from the stored `status`, which still says
`rollover`. Battlecards already show the researched rate, so the two disagree.

- NOAC (Toledo and 10 others): stored as expired May 2026. Research has Dynegy
  9.86¢ through June 2028 (Whitehouse: 10.171¢ through June 2027). Palmer Energy's
  NOAC page also lists 9.86¢ through June 2028 for Maumee.
- Dayton and Riverside: stored as expired with no contract. The City of Dayton and
  SOPEC list 10.691¢ from June 2026 to about June 2027.
- Anderson Township: renewed at 9.999¢ through December 2027 (township page).
- Fairfield: renewed at 10.07¢, June 2026 to May 2027 (city page).

## 2. Zones marked "no aggregation verified" that research shows as active (24)

`escalate-call` means the research itself asked for a phone check.

| Zone | File | Research rate ¢ | Research end | Verification |
|---|---|---|---|---|
| Clinton | akron_summit_medina | 10.399 | 2027-06 | escalate-call |
| Kenwood / Symmes Township | cincinnati_duke_suburbs | 10.19 | 2027-12 | likely |
| Mount Healthy | cincinnati_duke_suburbs | 9.89 | 2027-12 | escalate-call |
| Miami Township (Hamilton Co) | cincinnati_duke_suburbs | 10.299 | 2027-12 | likely |
| St. Bernard | cincinnati_duke_suburbs | 10.25 | 2027-12 | likely |
| Beavercreek | dayton_aes_suburbs | 8.699 | 2026-12 | confirmed |
| Huber Heights | dayton_aes_suburbs | 11.19 | 2027-06 | escalate-call |
| Xenia | dayton_aes_suburbs | — | — | likely |
| Urbana | dayton_aes_suburbs | 9.08 | 2028-05 | escalate-call |
| Athens / Ohio University Area | eastern_ohio_aep | 11.462 | 2027-06 | escalate-call |
| Logan | eastern_ohio_aep | 11.262 | 2027-06 | escalate-call |
| Gallipolis | eastern_ohio_aep | 11.262 | 2027-06 | escalate-call |
| Salem | ne_ohio_firstenergy | 9.79 | 2027-12 | escalate-call |
| Alliance | ne_ohio_firstenergy | 10.399 | 2027-06 | likely |
| Mansfield | ne_ohio_firstenergy | 10.399 | — | confirmed |
| Defiance | nw_central_ohio | 8.53 | 2028-05 | escalate-call |
| Sandusky | nw_central_ohio | 9.99 | 2027-12 | escalate-call |
| Ashland | nw_central_ohio | 9.61 | 2027-06 | escalate-call |
| Marietta | remaining_ohio_markets | — | — | escalate-call |
| McConnelsville / Morgan County | remaining_ohio_markets | 11.262 | 2027-06 | escalate-call |
| Powell | sopec_columbus_suburbs | 9.99 | — | confirmed |
| Warren City | youngstown_warren | 10.399 | 2027-06 | likely |
| Liberty Township (Trumbull) | youngstown_warren | 10.399 | 2027-06 | confirmed |
| Campbell | youngstown_warren | 10.37 | 2027-12 | escalate-call |

## 3. Gas zones

- Toledo file, all 8 zones: gas utility is stored as Dominion Energy Ohio. NOAC and
  other local sources point to Columbia Gas of Ohio. Check Waterville separately.
- Same file says NOAC is electric-only. NOAC published a gas aggregation FAQ in
  May 2024, so that is false. Current gas term not confirmed.
- NE Ohio file, all 13 zones: Dominion Energy Ohio became Enbridge Gas Ohio after the
  March 2024 sale. The Cleveland note also wrongly lists Columbia Gas as a former name.

## 4. Cooperatives

- The Frontier Power Company: stored as NW Ohio, based near Weston. It is based in
  Coshocton and serves mainly Coshocton and Tuscarawas counties.
- Mid-Ohio Energy: headquartered in Kenton; Richland County is not on the county
  list found.
- Tri-County Rural Electric: stored HQ is Defiance; sources give Malinta.
- "Ohio Valley Electric Cooperative": no evidence found that it exists. The October
  research already questioned it.
- Missing: Hancock-Wood, Midwest Electric (St. Marys), North Western Electric.

## 5. Other errors and stale values

- Wilmington: stored as AEP Ohio with no program. It is AES Ohio, and Clinton
  County's Dynegy program covers it (8.98¢ for 2026; 11.52¢ through June 2029 next).
- Cincinnati: the 10.44¢ term ended November 2026. Dynegy's page lists 10.67¢,
  November 2026 to June 2027 (one source).
- Duke default: 24 zones quote 10.70¢ in the takeaway or hook. PUCO's comparison
  page lists 10.49¢ for October and December 2026.
- MVCC communities at 9.049¢: Troy, Centerville and Kettering announce 11.53¢ from
  January 2027 through December 2029. Stored notes say December 2026.
- 50 zones have terms ending December 2026 and need new rates now.
- Port Clinton: sources conflict on Ohio Edison or Toledo Edison. Unresolved.
- CLAUDE.md: NOPEC is described at 9.999¢ (now 10.399¢ for Ohio Edison and
  Illuminating Company), and NOAC at 9.75¢ through about June 2027 (see section 1).

## 6. Stored value versus October research (83 zones)

A few differ only by a month at the end of the term.

| Zone | File | Stored ¢ | Stored end | Research ¢ | Research end | Verification |
|---|---|---|---|---|---|---|
| Akron | akron_summit_medina | 9.24 | 2026-06 | 9.95 | 2028-06 | likely |
| Green | akron_summit_medina | 9.24 | 2026-06 | 9.48 | 2027-06 | confirmed |
| Clinton | akron_summit_medina | — | — | 10.399 | 2027-06 | escalate-call |
| Mason | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Blue Ash | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Montgomery | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Anderson Township | cincinnati_duke_suburbs | 9.86 | 2026-05 | 9.999 | 2027-12 | likely |
| Fairfield | cincinnati_duke_suburbs | 9.39 | 2026-05 | 10.07 | 2027-05 | likely |
| Springdale | cincinnati_duke_suburbs | 9.29 | 2026-08 | 10.099 | 2027-11 | likely |
| Kenwood / Symmes Township | cincinnati_duke_suburbs | 10.7 | — | 10.19 | 2027-12 | likely |
| Colerain Township | cincinnati_duke_suburbs | 9.36 | 2026-06 | 10.299 | 2027-12 | likely |
| Delhi Township | cincinnati_duke_suburbs | 9.32 | 2026-06 | 10.39 | 2027-11 | likely |
| Forest Park | cincinnati_duke_suburbs | 9.58 | 2026-05 | 10.19 | 2027-12 | likely |
| Clearcreek Township | cincinnati_duke_suburbs | 9.45 | 2026-05 | 9.999 | 2027-12 | likely |
| Deer Park | cincinnati_duke_suburbs | 9.96 | 2026-07 | 10.299 | 2027-12 | likely |
| Hamilton Township (Warren Co) | cincinnati_duke_suburbs | 9.2 | 2026-07 | 10.21 | 2028-01 | confirmed |
| Liberty Township (Butler Co) | cincinnati_duke_suburbs | 9.37 | 2026-07 | 10.099 | 2027-07 | likely |
| Mariemont | cincinnati_duke_suburbs | 9.657 | 2026-08 | 10.299 | 2027-11 | likely |
| Springfield Township (Hamilton Co) | cincinnati_duke_suburbs | 10.29 | 2027-05 | 10.29 | 2027-12 | likely |
| Miami Township (Clermont Co) | cincinnati_duke_suburbs | 9.17 | 2028-06 | 9.999 | 2027-12 | likely |
| Golf Manor | cincinnati_duke_suburbs | — | — | 9.79 | 2026-12 | likely |
| Wayne Township (Warren Co) | cincinnati_duke_suburbs | — | — | 9.999 | 2027-06 | escalate-call |
| Springboro | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Morrow | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Batavia Township | cincinnati_duke_suburbs | — | — | 9.894 | 2027-11 | escalate-call |
| Pierce Township / Amelia | cincinnati_duke_suburbs | 9.199 | 2028-05 | 9.998 | 2027-05 | likely |
| Williamsburg | cincinnati_duke_suburbs | — | — | 9.38 | 2026-07 | escalate-call |
| Tate Township | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Goshen Township | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| New Richmond | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Oxford | cincinnati_duke_suburbs | 9.114 | 2026-06 | 10.251 | 2027-06 | likely |
| Seven Mile | cincinnati_duke_suburbs | — | 2025-09 | 9.096 | 2026-12 | escalate-call |
| Harrison | cincinnati_duke_suburbs | 9.24 | 2026-08 | 9.872 | 2027-11 | escalate-call |
| Oxford Township (Butler Co) | cincinnati_duke_suburbs | — | — | 8.731 | 2026-12 | escalate-call |
| Madison Township (Butler Co) | cincinnati_duke_suburbs | — | — | 9.77 | 2027-12 | escalate-call |
| Lemon Township | cincinnati_duke_suburbs | — | — | 8.846 | 2026-12 | escalate-call |
| Trenton | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Wyoming | cincinnati_duke_suburbs | — | — | 9.97 | 2026-07 | escalate-call |
| Cheviot | cincinnati_duke_suburbs | — | — | 9.5 | 2028-08 | confirmed |
| Mount Healthy | cincinnati_duke_suburbs | 10.7 | — | 9.89 | 2027-12 | escalate-call |
| Miami Township (Hamilton Co) | cincinnati_duke_suburbs | 10.7 | — | 10.299 | 2027-12 | likely |
| St. Bernard | cincinnati_duke_suburbs | 10.7 | — | 10.25 | 2027-12 | likely |
| Morgan Township (Butler Co) | cincinnati_duke_suburbs | 10.7 | — | 10.49 | — | escalate-call |
| Cleveland | cleveland_cuyahoga | 10.457 | 2027-07 | 10.457 | 2027-08 | confirmed |
| East Cleveland | cleveland_cuyahoga | — | — | 10.399 | 2027-06 | confirmed |
| Columbus | columbus_aep | 10.01 | 2027-06 | 10.01 | 2027-05 | likely |
| Beavercreek | dayton_aes_suburbs | 10.691 | — | 8.699 | 2026-12 | confirmed |
| Huber Heights | dayton_aes_suburbs | 10.691 | — | 11.19 | 2027-06 | escalate-call |
| Urbana | dayton_aes_suburbs | 10.691 | — | 9.08 | 2028-05 | escalate-call |
| Dayton | dayton_sw_ohio | 8.71 | 2026-06 | 10.691 | 2027-06 | likely |
| Riverside | dayton_sw_ohio | 9.333 | 2026-06 | 10.691 | 2027-06 | likely |
| Canfield | ne_ohio_firstenergy | 8.66 | 2026-05 | 9.98 | 2027-06 | escalate-call |
| Westlake | nopec_cuyahoga_suburbs | — | — | 11.24 | 2026-12 | confirmed |
| Wellsville | ohio_municipal_utilities | — | — | 9.56 | 2027-07 | likely |
| Cortland | ohio_municipal_utilities | — | — | 9.81 | 2027-12 | likely |
| Coldwater | ohio_municipal_utilities | — | — | 9.08 | 2028-05 | likely |
| Delphos | ohio_municipal_utilities | — | — | 10.87 | 2029-05 | likely |
| Ada | ohio_municipal_utilities | — | 2026-12 | 9.45 | 2026-12 | likely |
| Medina City | remaining_ohio_markets | 9.5 | 2028-06 | 9.65 | 2028-06 | escalate-call |
| Poland Township | remaining_ohio_markets | 8.69 | 2026-05 | 9.97 | 2027-12 | escalate-call |
| Licking County / Pataskala | remaining_ohio_markets | 10.01 | 2027-06 | 10.29 | 2026-12 | confirmed |
| Athens County (Rural AEP) | remaining_ohio_markets | — | — | 11.262 | 2027-06 | escalate-call |
| Hilliard | sopec_columbus_suburbs | 11.162 | 2027-05 | 9.59 | 2026-09 | escalate-call |
| Grandview Heights | sopec_columbus_suburbs | 11.162 | 2027-05 | 10.79 | 2027-12 | likely |
| Powell | sopec_columbus_suburbs | — | — | 9.99 | — | confirmed |
| Delaware (City) | sopec_columbus_suburbs | — | — | 9.28 | 2026-06 | escalate-call |
| Heath / Newark | sopec_columbus_suburbs | 10.01 | 2027-06 | 10.29 | 2026-12 | conflict |
| Toledo | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Perrysburg | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Maumee | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Sylvania | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Oregon | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Lucas County Unincorporated | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Rossford | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Northwood | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Waterville | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Whitehouse | toledo_lucas_noac | 9.75 | 2026-05 | 10.171 | 2027-06 | likely |
| Holland | toledo_lucas_noac | 9.75 | 2026-05 | 9.86 | 2028-06 | confirmed |
| Youngstown | youngstown_warren | 7.99 | 2026-06 | 9.97 | 2028-06 | escalate-call |
| Sebring | youngstown_warren | — | — | 10.399 | 2027-06 | escalate-call |
| Liberty Township (Trumbull) | youngstown_warren | — | — | 10.399 | 2027-06 | confirmed |
| Brookfield Township (Trumbull) | youngstown_warren | — | — | 11.07 | — | escalate-call |
| Campbell | youngstown_warren | — | — | 10.37 | 2027-12 | escalate-call |

## Sources (search results, 2026-12-25)

- https://palmerenergy.com/noac-2/
- https://www.sopec-oh.gov/rates/dayton
- https://www.daytonohio.gov/155/Electric-Power-Aggregation
- https://andersontownshipoh.gov/news-events/news/2026/03/10/electricity-aggregation-program-renewed-again
- https://www.fairfield-city.org/1096/Energy-Aggregation
- https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/cincinnati
- https://www.wnewsj.com/2026/10/26/clinton-county-locks-in-electric-aggregation-rate-with-dynegy-through-2029/
- https://troyohio.gov/articles/136.php
- https://www.ketteringoh.org/2027-electric-aggregation-program-summary-2/
- https://www.centervilleohio.gov/312/Electric-Aggregation
- https://www.hollandohio.com/wp-content/uploads/2024/05/NOAC-Gas-Agg-Program-Restart-FAQs-5-1-24-final.pdf
- https://www.dominionenergy.com/ohio/enbridge-update
- https://ohiocoopliving.com/co-op-spotlight-frontier-power-company
- https://midohioenergy.com/about-us
- https://www.nopec.org/residents/pricingrates/electric-pricing/the-illuminating-company
- https://energychoice.ohio.gov/ApplesToApplesComparision.aspx?Category=Electric19&TerritoryId=4&RateCode=1
