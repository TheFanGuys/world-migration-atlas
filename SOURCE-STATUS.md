# Verification status and source requests

Checked on 2026-11-29. The project has a clear internal ledger (`DATA.md`) but many country-video figures have not been checked against the original agency table. `DATA.md` is generated from the app's JSON; agreement between those files does **not** independently verify an agency figure. A number may be a stock (people residing abroad), an event (encounters), an application, an admission, or a removal. These cannot be summed as if they measure the same thing.

The previous audit compared 20 figures against the repo’s own JSON/data book, not against the original agency workbooks. **Twenty independent original-source checks remain outstanding**; internal agreement is not external verification.

## Needed to close the remaining source gaps

1. Original data files, source URLs, and the frame-by-frame extraction/calculation for **America 1960–2026 v8**, **UK 1961–2026 v6**, **Canada 1961–2026 draft 1**, **Australia 1960–2025 draft 1**, and **India emigration 1960–2026 v2**. The videos themselves would help trace transcription, but agency tables are required for verification.
2. U.S. original annual CBP tables with the exact series, region, fiscal years, encounter versus apprehension definitions, and the FY2026 cutoff. The former animated border series is now panel-only and split at FY2000. Its video-derived approximations remain explicitly labeled as such.
3. U.S. original ICE and DHS tables identifying removals versus returns, agency scope, and the FY2026 cutoff. The former combined series is now split and panel-only; its historical agency coverage remains unresolved.
4. UK ONS/Home Office original annual arrivals, small-boat and enforced-return tables, including calendar versus financial years and any incomplete 2026 counts.
5. Canada IRCC/CBSA/Statistics Canada original tables and dates; verify the Roxham Road label against the source's actual geographic coverage, and calendar-versus-fiscal year for removals.
6. Australia ABS/Home Affairs original annual tables, with financial/calendar bases. The country file says pre-2015 arrival planes fall back to *net* overseas migration, which is not gross arrivals; this animation remains a known limitation until original gross inflows are added.
7. World Bank 1960/1970/1980 and UN 1990 original workbook rows and code mappings, to quantify breaks at the join for every country and territory, and to reconcile Puerto Rico and other territories. The map now marks the source seam and excludes U.S.–Puerto Rico corridors, without silently editing the upstream totals.
8. Direct original reports and methodology for the FAIR, CIS, Pew and CMS comparison. The CMS link is secondary reporting. Each card now emphasizes its different reference date; this is not a common-year series.
9. The precise upstream source/version and usage terms for the county geometry and the third-party intermediary copy. Confirm the source license for the specific World Bank migration database, not merely the Bank's default terms.
10. Real iPhone Safari/VoiceOver results for keyboard/search, landscape and portrait, slow/offline network, reduced motion, contrast and target size. Desktop checks are not a substitute.

## Rules before marking a series verified

Record URL, issuing agency, table name/ID, release/version, units, reference period, full/partial year, geography, definition, retrieval date, original value, transformed value and calculation. Compare a sample against the original download. Mark approximations and series breaks. Do not turn an encounter, application, return, or net-migration estimate into a count of people entering the country.
