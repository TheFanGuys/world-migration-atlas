# Data provenance and reuse

The MIT license in `LICENSE` applies only to the original app code. It does not relicense the inputs in `data/` or any third-party geometry. Attribution below describes sources; it is not a blanket permission for every redistribution. The source files have been transformed, joined, and interpolated for the visualization; this site is not an official UN, World Bank, or Census product.

| Files | Origin and attribution | Terms and status |
|---|---|---|
| `data/un-2024.json` | United Nations DESA Population Division, *International Migrant Stock 2024*. https://www.un.org/development/desa/pd/content/international-migrant-stock | UN states CC BY 3.0 IGO. Credit the UN and indicate transformations. https://creativecommons.org/licenses/by/3.0/igo/ |
| `data/wb-1960-2000.json` | World Bank, *Global Bilateral Migration Database* (Özden, Parsons, Schiff and Walmsley, 2011). https://databank.worldbank.org/source/global-bilateral-migration/preview/on | World Bank datasets are generally CC BY 4.0 with additional dataset terms unless labeled otherwise. Confirm the exact database terms before redistributing this transformed file. https://www.worldbank.org/ext/en/legal/terms-conditions/datasets |
| `data/population-1960-1985.json` | World Bank, World Development Indicators SP.POP.TOTL. https://data.worldbank.org/indicator/SP.POP.TOTL | World Bank dataset terms above; credit the dataset and provider. |
| `data/us-counties.json` | U.S. Census Bureau, ACS 2020–2024 5-year tables B05002/B05006, via `joshgreenman1973/foreign-born-map`; county geometry also needs its original source recorded. | Census public statistics and the intermediary's geometry/processing require separate attribution. Verify the intermediary's license and original geometry source before advertising standalone reuse. https://www.census.gov/about/policies/citation.html |
| `data/map.json`, `data/map-detail.json` | Natural Earth geometry via `topojson/world-atlas`; see README. https://github.com/topojson/world-atlas | Retain upstream software/geometry notices and confirm the version and shape conversion source. |
| `data/countries/*.json` | Creator's transcription from country videos; agencies named in each file and `DATA.md`. | These files mix government statistics, estimates and original transcription. There is no blanket data license; obtain original table references and source-specific terms before independent redistribution. |

If you reuse this project, cite the underlying sources and explain changes, dates, and assumptions. Do not imply that the UN, World Bank, Census, or the named agencies endorse this atlas. A GitHub issue is public; do not upload private records.
