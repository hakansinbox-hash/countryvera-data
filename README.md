# CountryVera data

Public country data files for the CountryVera app by HKThings™. The app downloads `v2/manifest.json` once a day; if the version is new, it downloads `v2/countries.json`, checks size and SHA-256, and uses it from the next start. Nothing personal is sent.

Sources and licences are listed inside the app (Settings > Sources and licences) and in each record. Contact: hkthings.app@gmail.com


## v3 (CountryVera build 3 and later)

- `v3/manifest.json`, `v3/countries.json`: country data. Checked every Monday by `tools/weekly.py` (GitHub Actions). A changed World Bank value is published only after it stays the same for 7 days; big jumps in population or area wait for a person (`v3/report.md`).
- `v3/borders10m/{CC}.json`: Natural Earth 1:10m country borders (public domain), loaded by the app for deep zoom.
- `v3/extras/bluemarble.jpg`: NASA Blue Marble Next Generation via NASA GIBS (public domain; use does not imply NASA endorsement).
- `v2/` stays as it was for build 2.
