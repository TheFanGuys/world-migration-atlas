# World Migration Atlas

Migrant stocks for countries worldwide through 2024, with selected newer national data. Press play to watch it change, tap any country for its card, or switch to **map only**.

**Live map:** https://thefanguys.github.io/world-migration-atlas/

## Where the numbers come from

- **1990–2024, every country and every country-to-country move of 100,000+ people:** UN DESA Population Division, *International Migrant Stock 2024* (CC BY 3.0 IGO). Counts are people living in a country they weren't born in, estimated every five years; the map draws straight lines between data years and marks those with ≈.
- **1960–1980, every country and every country-to-country move of 100,000+ people:** World Bank, *Global Bilateral Migration Database* (Özden, Parsons, Schiff & Walmsley, 2011), every 10 years. Joined to the UN figures at 1990.
- **Added country data:** files in `data/countries/`. The first five (United States, United Kingdom, Canada, Australia, India) come from Chris Fogarty's country migration videos and reach back to 1960.

## Help fill the gaps

Most countries have nothing after 2024 yet, and no yearly arrival, boat, border or removal numbers. The site lists every gap with links to sources and a **Send data** button. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Files

Every input number the map uses, with its reported source category, is listed in [DATA.md](DATA.md). Many video-derived figures still need original-table verification; see [SOURCE-STATUS.md](SOURCE-STATUS.md).


| File | What it is |
|---|---|
| `index.html` | The whole app — one file, no build step |
| `data/map.json` | Country shapes, light version that loads first (Natural Earth via world-atlas) |
| `data/map-detail.json` | Detailed country shapes, swapped in after the page loads |
| `data/un-2024.json` | UN migrant stock 2024 and population, in thousands |
| `data/wb-1960-2000.json` | World Bank migrant stock 1960–2000, in people |
| `data/us-counties.json` | U.S. county shapes and ACS 2020–2024 born-abroad shares and top countries of birth (loads only in county view) |
| `data/population-1960-1985.json` | World Bank population 1960–1985, in thousands (for % of population) |
| `data/countries/*.json` | Added data, one file per country |
| `data/TEMPLATE.csv` | Blank sheet for sending numbers |

## Run it yourself

Turn on GitHub Pages (Settings → Pages → Deploy from branch → `main` / root). Opening `index.html` straight from your computer won't load the data — it has to be served by a website.

## Definitions and reuse

The global map's corridors are birthplace–residence stocks, not observed journeys in that year. Between source years, values are linear estimates. World Bank observations end in 1980 for the early map, and the 1990 join changes source to UN DESA. Values are blank after a series' last observation. Some selected yearly country measures come from videos and await reconciliation with original agency tables; see [SOURCE-STATUS.md](SOURCE-STATUS.md). Do not add annual categories to migrant stocks or to each other.

The app's original code is MIT licensed (see [LICENSE](LICENSE)). The source datasets, map geometry, and third-party material have their own terms; the MIT license does not cover those items. See [DATA-RIGHTS.md](DATA-RIGHTS.md) and the originating sources before redistribution.
