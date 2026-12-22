In 1868, after the harvest failed, 138,000 people died in Finland: one in 13 of the population, and three times as many as were born. Nearly four babies died that year for every ten born. In 2025 it was fewer than two in every thousand. This dataset has the figures for every year since 1749.

## What stands out

- **Deaths have outnumbered births every year since 2016.** Before that it had happened in only 12 years since 1749, all of them years of war, famine or epidemic, and most recently in 1940. In 2025, 59,000 people died and 46,000 were born.
- **The population still grows, because of migration.** Between the end of 2015 and the end of 2025 deaths exceeded births by 101,000, but 270,000 more people moved in than left. Finland now has 5.7 million people.
- **Fewer babies were born in 2023 than in the famine year of 1868**: 43,400 against 43,800, in a country with three times as many people. It was the lowest number since 1836.
- **The biggest baby year was 1947**, with 108,000 births. The country had 3.9 million people then.

## Data

- `population.csv`: one row per year from 1749. Population on 31 December, births, deaths, natural increase, marriages, and birth and death rates; infant mortality from 1751, divorces from 1878, infant deaths from 1866, migration from 1945.
- `births-infant-deaths-by-sex.csv`: births of boys and girls from 1751, with infant deaths from 1866.

## Caveats

- **Finland's borders and coverage changed.** The Vyborg province added 185,000 people at the end of 1811, and [Orthodox Christians](https://fennia.journal.fi/article/download/3771/3562), first counted in 1830, another 25,000. There is no large drop after Finland lost land to the Soviet Union in 1940 and 1944, because the roughly 420,000 people from there moved to the rest of the country.
- **War deaths are included.** The [cause-of-death report for 1940](https://otos.stat.fi/bitstreams/40f44b39-ae4a-41fd-b50d-082fdd6f9abb/download) (in Finnish) puts 19,000 of that year's deaths down to the war. For 1918, the year of the civil war, statisticians at the time thought the total was about a thousand too low.
- **Births minus deaths does not equal the change in population before 1945**, when migration figures begin. After that, births minus deaths plus net migration comes close, and corrections leave the gaps: the largest is 12,000, in 1971.
- **Infant mortality divides a year's infant deaths by the same year's births.** Births fell by a quarter in 1868, which pushes that year's rate up.
- Births, deaths and marriages for 1749 and 1750 look rounded to the nearest hundred, as does the 1749 population.

## Source and licence

Statistics Finland, StatFin database: tables [12at](https://pxdata.stat.fi/PxWeb/pxweb/en/StatFin/StatFin__kuol/12at.px/) (vital statistics and population), [12aq](https://pxdata.stat.fi/PxWeb/pxweb/en/StatFin/StatFin__kuol/12aq.px/) (infant mortality) and [12dj](https://pxdata.stat.fi/PxWeb/pxweb/en/StatFin/StatFin__synt/12dj.px/) (births by sex). Licensed under [Creative Commons Attribution 4.0](https://stat.fi/en/about-us/get-to-know-statistics-finland/legislation/terms-of-use): credit Statistics Finland. DataHub calculated the birth and death rates.

See also [Sweden](https://datahub.io/core/sweden-population), [the Netherlands](https://datahub.io/core/netherlands-population) and [Ireland](https://datahub.io/core/ireland-population).

## Upkeep

Updated annually. Statistics Finland adds each new year in the spring; the 2026 figures are due on 23 April and 2 June 2027. A job checks every month and publishes if the data check passes. Figures above are from the May 2026 release.
