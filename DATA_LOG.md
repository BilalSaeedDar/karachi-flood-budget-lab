# Data log

## OpenStreetMap waterways
- File: osm_waterways_2026-12-29.geojson
- Source: overpass-turbo.eu, 29 December 2026
- Query: `[out:json][timeout:60]; way["waterway"](24.75,66.85,25.10,67.30); out geom;`
- Contents: 503 pieces (212 stream, 149 drain, 61 canal, 56 river, 25 other)
- Limits: volunteer-mapped, completeness unchecked; 40 named; 9 with width
- Licence: © OpenStreetMap contributors, ODbL

## Flood reports (Dawn)
- File: flood_reports.csv
- Source: 5 Dawn articles (links in the file), collected 30 December 2026
- Collected by: Claude (AI), at my request
- Checked by me: all 61 rows, against all 5 articles
- Limits: heavy-rain days only, not randomly chosen; one newspaper;
  possible reporting bias; some rows from social media or photo captions

## Places, drains and roads (30 December 2026)
- Files: places_2026-12-30.geojson, drains_roads_2026-12-30.geojson
- Source: overpass-turbo.eu, box 24.70,66.80,25.30,67.50
- Licence: © OpenStreetMap contributors, ODbL
- Place matching (by Claude): 21 matched, 3 to check, 6 roads,
  2 no single point, 13 not found
- Result (compare_channels.py, written by Claude): median 1,098 m for
  flood places vs 1,109 m for all suburbs and neighbourhoods.
  No clear difference.
