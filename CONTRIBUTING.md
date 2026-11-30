# How to add data

Thanks for helping fill in the World Migration Atlas. You don't need to code.

## The easy way (no code)

1. Open the map and go to **Missing data**: https://thefanguys.github.io/world-migration-atlas/#missing
2. Pick a country and a gap — for example *Mexico · People arriving · 1960–1989*.
3. Tap **How to get it** under that gap. It names the exact database, what to pick in each box, and which years. The main sources:
   - **World Bank DataBank: Global Bilateral Migration**, every pair of countries for 1960, 1970, 1980, 1990 and 2000. Use it for the 1960–1989 gaps: https://databank.worldbank.org/source/global-bilateral-migration/preview/on
     Pick **Country Origin**, **Country Dest**, **Migration by Gender** (Total) and **Year**, then **Download options** → CSV or Excel.
   - **The country's own statistics office**, for 2025. The UN's list is at https://unstats.un.org/home/nso_sites/ (the page is headed "Partners"; some links on it are old).
   - Gaps marked **Not published yet** can't be filled until the numbers come out.
4. Tap **Send data** next to the gap. A form opens here on GitHub with the country already filled in. Paste the numbers as `year, people`, paste your source link, and submit.
5. A maintainer checks it and adds it. The map then uses your numbers and credits you.

### What counts

- **Arriving** = everyone living in the country who was born somewhere else (the "foreign-born" or "immigrant stock").
- **Leaving** = everyone born in the country who now lives somewhere else (the "emigrant stock" or "diaspora", born there only — not descendants).
- **Country to country** = e.g. people born in Mexico living in the United States.
- Use **head counts**, not yearly arrivals. If the census counted citizenship instead of birthplace, say so in the notes.

## The direct way (for people comfortable with GitHub)

Each country with added data has a file in `data/countries/`, named by its 3-letter code (`MEX.json`). Copy `data/countries/USA.json` as a pattern:

```json
{
  "iso3": "MEX",
  "name": "Mexico",
  "credit": "Your name — where it came from",
  "sources": ["INEGI census 1960–1990"],
  "arriving": { "label": "Born abroad, living in Mexico", "points": [[1960, 223000], [1970, 191000]] },
  "leaving":  { "label": "Born in Mexico, living abroad", "points": [[1960, 575000]] },
  "destinations": { "USA": [[1960, 576000]] },
  "origins": { "GTM": [[1980, 41000]] },
  "notes": ["Anything a reader should know"],
  "facts": ["Optional extra numbers shown on the card"]
}
```

- `points` are `[year, people]`. Years can have decimals (2024.5 = mid-2024).
- `destinations` = people born here living in that country. `origins` = people born in that country living here.
- Yearly flows (the moving planes, boats and walkers in the country view) go in `"flows"`. Each one is
  `{"key": "removed", "label": "Removed", "kind": "plane-out", "color": "#ff5a5a", "points": [[2020, 3383]]}`.
  `kind` is `plane-in`, `plane-out` (removals), `boat-in`, `walk-in` (with `"from": "MEX"` for the country they come from) or `panel` (number only).
  See `data/countries/GBR.json` for a full example.
- Add the 3-letter code to `data/countries/index.json`, then open a pull request.

Where a country file has numbers, the map uses them instead of the UN figures for those years.

## How submissions are reviewed

A maintainer checks the original source URL and table, exact metric, geographic coverage, units, year basis, and whether the year is complete. They compare a sample of values with the downloadable original, check for duplicates and overlap, and note conflicts before changing the map. An issue may stay open if an original table, definition, or licensing term cannot be established. A video or news article alone is insufficient to verify a new annual series. An accepted change cites its source and calculation in `DATA.md` and a machine-readable source record when available. Corrections are welcome through a new issue referencing the old one. There is no guaranteed review time.

GitHub issues are public. Your GitHub handle and anything you type or upload may be visible to everyone. Do not submit personal information or private records. The optional credit field controls attribution in the app; leaving it blank avoids an extra name in the app but does not hide the public GitHub issue. Contributions to code are offered under MIT; submitted data retains the source's rights and must be reusable on this site.
