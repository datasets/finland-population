# Provenance

Raw responses from Statistics Finland's open StatFin database (PxWeb API), retrieved 23 December 2026 with `python3 scripts/build.py --archive`. Each is a POST to the table address with response format json-stat2.

| File | Table | Table last updated | sha256 |
|---|---|---|---|
| kuol-12at.json | https://pxdata.stat.fi/PXWeb/api/v1/en/StatFin/kuol/12at.px | 2026-05-27 | aca4c8055284c8293cb5831983cc83029a90375d811c20384f087dab7fa6086d |
| kuol-12aq.json | https://pxdata.stat.fi/PXWeb/api/v1/en/StatFin/kuol/12aq.px | 2026-04-24 | 62d60cb6db5875ea7206a90dc6c130a629c78e1a282315a31b398629083cf3a6 |
| synt-12dj.json | https://pxdata.stat.fi/PXWeb/api/v1/en/StatFin/synt/12dj.px | 2026-04-24 | 0ff617a7550bfa0b6c95a4e2663d9822f01378a4766540e34e338d7c2a9a0857 |

Licence, from https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use: "Statistics Finland's open data materials and public content of the web service are covered by the Creative Commons Attribution 4.0 International licence."

Robots: pxdata.stat.fi has no robots.txt (404); stat.fi's bars only AhrefsBot. API limits, from https://pxdata.stat.fi/api1.html: 100,000 cells a query, 30 queries in 10 seconds.

Release dates, from the calendar on https://stat.fi/en/statistics/kuol: Deaths 2026 on 23 April 2027; Deaths 2026, vital statistics and population on 2 June 2027.

## Evidence for the caveats

- War deaths: Official Statistics of Finland VI:99, causes of death 1939 and 1940, https://otos.stat.fi/bitstreams/40f44b39-ae4a-41fd-b50d-082fdd6f9abb/download (section I: 18,892 died in the war in 1940, listed as part of the year's total, which this report puts at 73,696 against 71,846 in table 12at). VI A:111, vital statistics 1941-50, https://otos.stat.fi/bitstreams/1986413c-862e-48f2-95a2-e26164e426e8/download (section V: "all deaths" includes war deaths in Finland and abroad and people missing in the war; its yearly totals equal table 12at).
- 1918: population report for 1918, https://otos.stat.fi/bitstreams/725b38ec-49c2-43df-9614-ba51d05fe130/download (same total, 95,102; says the true number is probably about a thousand higher).
- Ceded areas: Official Statistics of Finland VI C:101, https://otos.stat.fi/bitstreams/6ca4cd81-3ec5-4db7-93a7-765170d39684/download (425,301 residents at the end of 1940; 421,335 displaced people at the end of 1945).
- 1811 and 1830: John Westerholm, "Populating Finland", Fennia 180 (2002), page 125, https://fennia.journal.fi/article/download/3771/3562.
- Table 12at's own note names the war years 1789-1791, 1808-1809, 1918 and 1940, the cholera years 1833 and 1836 and the Great Famine of 1866-1868, and says population for 1891 to 1939 was corrected in 1949.
