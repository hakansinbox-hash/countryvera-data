# CountryVera data

Public country data files for the CountryVera app by HKThings™. The app downloads `v2/manifest.json` once a day; if the version is new, it downloads `v2/countries.json`, checks size and SHA-256, and uses it from the next start. Nothing personal is sent.

Sources and licences are listed inside the app (Settings > Sources and licences) and in each record. Contact: hkthings.app@gmail.com


## v3 (CountryVera build 3 and later)

- `v3/manifest.json`, `v3/countries.json`: country data. Checked every Monday by `tools/weekly.py` (GitHub Actions). A changed World Bank value is published only after it stays the same for 7 days; big jumps in population or area wait for a person (`v3/report.md`).
- `v3/borders10m/{CC}.json`: Natural Earth 1:10m country borders (public domain), loaded by the app for deep zoom.
- `v3/extras/bluemarble.jpg`: NASA Blue Marble Next Generation via NASA GIBS (public domain; use does not imply NASA endorsement).
- `v2/` stays as it was for build 2.


## v4 (CountryVera build 4 and later)

- `v4/manifest.json`, `v4/countries.json`: country data, checked every Monday by `tools/weekly.py`. From build 5 the check also refreshes SEC company revenues each month and lists leader differences found in Wikidata for a person to check (never published automatically).
- `v4/borders10m/` and `v4/extras/`: same as in v3, served from v4 from build 5 on.

The 10 December 2026 country update includes named geographic points from [GeoNames](https://www.geonames.org/export/) (CC BY 4.0; selected records, rounded coordinates), annual regime observations from [V-Dem via Our World in Data](https://ourworldindata.org/grapher/political-regime), selected July office-holder observations from [WhoGov V4.0, Nyrup and Bramwell](https://doi.org/10.18710/OLPOZK) (CC BY 4.0), archived [World Factbook](https://github.com/factbook/factbook.json) entries and individually cited exceptions. Annual observations are not exact dates of office. Geographical points do not describe the extent of a feature. Public data updates do not include private SIPRI datasets.

## v9/roads (CountryVera build 9, separate licence)

The `v9/roads/` folder is the independent database of named major roads used by the app's Country > Transport > Roads list, derived from OpenStreetMap (planet file of 7 December 2026). It is licensed under the ODbL 1.0 (© OpenStreetMap contributors); see its README and LICENSE. That licence covers only that folder.

## cshapes/ (separate licence)

The `cshapes/` folder holds simplified borders derived from CShapes 2.0 (ETH Zurich). It has its own licence, CC BY-NC-SA 4.0, and its own README. That licence covers only that folder, not the rest of this repository.
