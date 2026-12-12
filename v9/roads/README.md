# CountryVera major road names, build 9

This directory is the complete, machine-readable derivative database of named major roads supplied with CountryVera 0.9.0. Use, copy and adapt it under the [Open Database Licence 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (full text in `LICENSE`). It is separate from the app and its other datasets. No SIPRI data is included. The road lines drawn in the app (GRIP4) and the road network totals (World Factbook) are not part of this database.

Data: © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the ODbL. Extracted from the OpenStreetMap planet file `planet-261207.osm.pbf` (replication timestamp 2026-12-07T01:00:02Z), downloaded on 12 December 2026 from the [OpenStreetMap AWS open-data mirror](https://registry.opendata.aws/osm/). Country outlines: [Natural Earth](https://www.naturalearthdata.com/) (public domain); reference adjustments use the [State of Palestine administrative boundaries](https://data.humdata.org/dataset/cod-ab-pse), Palestinian Authority Ministry of Planning via OCHA/HDX (CC BY-IGO).

Method. Ways tagged `highway=motorway`, `trunk` or `primary` that carry a `ref`, `int_ref` or `name` were taken from the planet file with [osmium](https://osmcode.org/osmium-tool/) and clipped to CountryVera's simplified country outlines, so a road that crosses a border appears in each country it enters. Per country, ways were grouped by each value of `ref` and `int_ref` (spaces and hyphens ignored; spelling variants under 5 % and under 10 km of a road are dropped as likely border slivers); ways without a ref were grouped by name and split into connected pieces. Link roads (`*_link`) are not included. Each country file keeps at most 300 roads, ordered by class (motorway, trunk, primary) and then length.

Each `{CC}.json` file (ISO 3166-1 alpha-2) is an array of records:

- `n`: the ref as mapped (for example `A 7`, `E11`, `I 95`), or the name for roads without a ref
- `name`: optional; the English name (`name:en`) where mapped, otherwise the local name; for ref roads only when one name covers at least 30 % of the length
- `t`: `Motorway`, `Trunk` or `Primary`, the class with the most length
- `s`: `osm`
- `c`: longitude, latitude of the middle of the longest mapped piece
- `b`: bounding box `[west, south, east, north]`
- `km`: approximate length inside the country (haversine; one-way carriageways and motorways counted at half length so twin carriageways are not counted twice)
- `u`: the longest OpenStreetMap way of the road
- `detail`: optional; local name and other refs signed on the same ways

Lengths, points and boxes are approximate and depend on how complete and consistent the mapping is in each country. They are not statements about sovereignty, road status or current conditions, and must not be used for navigation. Countries with no qualifying named roads have an empty array.
