# FORGE factual review, December 22, 2026

Review only. No zone data was changed.

**Evidence limits.** Official pages could not be opened from this environment (nopec.org, energychoice.ohio.gov
and constellation.com were unreachable), so "web" below means a search result summarizing the page, not a page read
in full. "Ledger" means FORGE's own `data/research/rate_ledger.csv`, accessed October 14, 2026. Open the page before
writing a value to a zone file.

Scope: 427 zones in `data/regions/`, checked for internal contradictions and against the ledger. Web checks covered
expired, expiring and contradictory records only. Gas records hold no rates, so there were none to check.

## 1. False: all 26 "Rollover" zones on /weekly have a successor program on record

These are listed as expired and ranked as the hottest targets. Many of their stored hooks say accounts lost price
protection or moved to utility default. The battlecards already show most successor rates from the research data, but
`status`, `takeaway` and `hook` in the region files were never updated, and /weekly sorts by `status`.

| Zone | File says ended | Successor | Evidence |
|---|---|---|---|
| Toledo, Perrysburg, Maumee, Sylvania, Oregon, Rossford, Northwood, Waterville, Holland, Lucas County Unincorporated | 9.75¢, May 2026 | Dynegy 9.86¢ through June 2028 | Web: NOAC FAQ, June 5, 2026 (names the cities and Holland; confirm Lucas County separately). Ledger |
| Dayton | 8.71¢, June 2026 | SOPEC / AEP Energy 10.691¢ through June 2027 | Web: SOPEC page. Ledger |
| Anderson Township | 9.86¢, May 2026 | Dynegy 9.999¢ through Dec 2027 | Web: Dynegy. Ledger |
| Clearcreek Township (Duke) | 9.45¢, May 2026 | Dynegy 9.999¢ through Dec 2027 | Web: Dynegy, township notice. Ledger |
| Colerain Township | 9.36¢, June 2026 | Dynegy 10.299¢ through Dec 2027 | Web: Dynegy terms. Ledger |
| Deer Park | 9.96¢, July 2026 | Dynegy 10.299¢ through Dec 2027 | Web: Dynegy. Ledger |
| Delhi Township | 9.32¢, June 2026 | Dynegy 10.39¢ through Nov 2027 | Web: Dynegy, township. Ledger |
| Fairfield | 9.39¢, May 2026 | Dynegy 10.07¢ through May 2027 | Web: city, Dynegy. Ledger |
| Liberty Township (Butler) | 9.37¢, July 2026 | Constellation 10.099¢ through July 2027 | Web: Constellation mailer; an undated township page says there is no program. Ledger |
| Springdale | 9.29¢, Aug 2026 | Dynegy 10.099¢ through Nov 2027 | Web: city, Dynegy. Ledger |
| Mariemont | 9.657¢, Aug 2026 | Dynegy through Nov 2027. Rate conflict: 10.54¢ (web) or 10.299¢ (ledger); 10.54¢ may be the renewable option | Confirm the rate |
| Akron | 9.24¢, June 2026 | Dynegy 9.95¢ through June 2028 | Ledger only |
| Forest Park | 9.58¢, May 2026 | Dynegy 10.19¢ through Dec 2027 | Ledger only |
| Green | 9.24¢, June 2026 | NOPEC 9.48¢ through June 2027 | Ledger only |
| Hamilton Township (Warren) | 9.2¢, July 2026 | Direct Energy 10.21¢ through Jan 2028 | Ledger only |
| Riverside | 9.333¢, June 2026 | SOPEC / AEP Energy 10.691¢ through June 2027 | Ledger; web support is only a LinkedIn post |
| Whitehouse | 9.75¢, May 2026 | SOPEC / AEP Energy 10.171¢ through June 2027. The NOAC label also looks wrong | Ledger only |

The same problem affects rollover zones outside that list:

- Harrison: Constellation 9.872¢ through Nov 2027 (web, ledger).
- Oxford: SOPEC 10.251¢, June 2026 to 2027 (web, ledger).
- Youngstown: Dynegy 9.97¢ through June 2028 (web result for the city letter, ledger).
- Poland Township: Dynegy 9.97¢ through Dec 2027 (web, ledger).
- Canfield: Dynegy 9.98¢ through June 2027 (ledger only).
- Girard: 9.10¢ through Dec 2026 per the city FAQ, then Dynegy 11.46¢ through Dec 2027 (web).
- Seven Mile: Constellation 9.096¢ through Dec 2026 (ledger only).

## 2. False: "AES raised its standard rate 22.7% to 10.691¢"

Found in Beavercreek, Huber Heights and Urbana, and in Dayton's text. 8.71¢ and 10.691¢ are **Dayton's SOPEC program
rates**, not the AES Ohio default. The AES residential Price to Compare went from 9.45¢ to 10.86¢, about +15%.
/weekly currently shows "+22.7% vs prior" beside unrelated program rates for these towns.

All three are also marked "no aggregation verified", which is contradicted:

- Beavercreek: Constellation 8.699¢ through Dec 2026. A Nov 2, 2026 city notice, seen in one search result, says the
  program will pause and accounts return to AES default. A second search did not find it. If confirmed, this is a
  genuine and immediate opening.
- Huber Heights: SOPEC member. The ledger has 11.19¢ through June 2027; the web did not confirm the rate.
- Urbana: Dynegy 9.08¢ through May 2028 (ledger only).

`CLAUDE.md` line 129 labels the same figures "Dayton/AES Ohio", which may be where the mix-up began.

## 3. False: "no aggregation" for other Duke-area towns

The ledger has programs for Symmes Township (Dynegy 10.19¢), Miami Township in Hamilton County (10.299¢),
Mount Healthy (9.89¢) and St. Bernard (10.25¢). Their hooks treat accounts as being on Duke default.

## 4. Out of date

- **Duke default 10.70¢** appears in 27 zone records. It was the June 2026 figure. October was 10.49¢, and web results
  mostly give 10.49¢ for December, though two sites say about 10.0¢.
- **Cincinnati** 10.44¢ ended in November. The city lists 10.67¢ for Nov 2026 to May 2027; Dynegy's page says variable.
- **Sharonville** stores +42.9%. Moving from 9.39¢ to WGL's 10.276¢ is +9.4%. The WGL term began in November.
- **Grandview Heights, Hilliard**: stored as SOPEC 11.162¢. The ledger has Grandview on Dynegy 10.79¢, and Hilliard on a
  Dynegy term that ended in Sept 2026.
- **Heath / Newark, Licking County / Pataskala**: stored 10.01¢; the ledger has Dynegy 10.29¢ through Dec 2026.
- **Miami Township (Clermont)**: stored 9.17¢; ledger 9.999¢. **Medina City**: stored 9.5¢; ledger 9.65¢.
  **Pierce Township**: stored 9.199¢; ledger 9.998¢.
- **CLAUDE.md** lists NOPEC at 9.999¢ as current. The standard rate has been 10.399¢ (10.499¢ AEP) since September.
  Its NOAC line (9.75¢ through about June 2027) is also wrong.

## 5. Changes in the next few weeks

50 zones carry a December 2026 end date.

- **Miami Valley group**: Dynegy 11.53¢ from Jan 2027 through Dec 2029, up from 9.049¢ (+27.4%). Already on the cards,
  except **Oakwood**, whose card shows no future rate. Confirm Oakwood belongs to the renewal.
- **Miami County and Greene County**: Dynegy 11.52¢ through June 2029 (web: county pages). **Missing from FORGE.**
- The other December 2026 county programs have no successor rate stored. Only Wood and Clark were searched by name,
  and nothing was found.
- Ohio Edison, Illuminating, Toledo Edison and AEP default prices expire December 31. No January figure was found.

## 6. Unsupported prior rates

- Cleveland Heights, Richmond Heights and South Euclid use a placeholder prior of 7.0¢, producing a **+51.4%** increase.
  FORGE's own check flags it as unsourced. Do not quote it.
- Mahoning/Trumbull zones use a rounded 7.9¢ prior (+28.4%) with the same flag.

## Suggested order of fixes

1. Update the 26 rollover zones from the successor terms, keeping the old rates as genuine history.
2. Remove the 22.7% claim and "no aggregation" label from Beavercreek, Huber Heights and Urbana.
3. Add the Miami County and Greene County January rates.
4. Blank the 7.0¢ and 7.9¢ priors until sourced.
5. Make /weekly use the research term rather than the stored `status`, so the two cannot disagree again.

## Web sources

- NOAC FAQ: https://s3.us-east-2.amazonaws.com/ottawahills-new/documents/NOAC-Elec-Agg-Program-FAQs-6-5-26-Final.pdf
- Dayton: https://www.sopec-oh.gov/rates/city-of-dayton/
- AES Ohio: https://www.aes-ohio.com/generation-prices
- Beavercreek pause: http://www.beavercreekohio.gov/m/newsflash/Home/Detail/466
- Cincinnati: https://www.cincinnati-oh.gov/oes/buildings-and-energy/aggregation-program/
- Miami Valley group: https://www.ketteringoh.org/2027-electric-aggregation-program-summary-2/
- Miami County: https://www.miamicountyohio.gov/electric-and-natural-gas-aggregation/
- Greene County: https://www.greenecountyohio.gov/1007/Electric-Aggregation
- Anderson: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/anderson-township-hamilton
- Clearcreek: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Clearcreek-Township-Warren-Duke
- Colerain: https://www.dynegy.com/-/media/Muni-Agg-Terms-and-Conditions/Colerain-Twp-Hamilton--DUKE-C01070669-C01070671.pdf
- Deer Park: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Deer-Park
- Delhi: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Delhi-Township-Hamilton
- Fairfield: https://www.fairfield-city.org/1096/Energy-Aggregation
- Liberty (Butler): https://www.constellation.com/content/dam/constellation/Governmental%20Aggregation/Ohio/63788-Liberty-Toolkit.pdf
- Springdale: https://springdaleohio.gov/community/city_services/aggregate_energy_programs.php
- Mariemont: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Mariemont
- Harrison: https://www.harrisonohio.gov/342/Energy-Aggregation
- Oxford: https://www.cityofoxford.org/departments/city_manager/sustainability/electrical_aggregation_program.php
- Poland Township: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Poland-Township-Mahoning
- Girard: https://www.dynegy.com/municipal-aggregation/communities-we-serve/ohio/Girard
- Youngstown: https://youngstownohio.gov/sites/default/files/forms/COY%20Electric%20Aggregate%20June%202026.pdf
- Duke default: https://wattkarma.com/areas-served/duke-energy-ohio
