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
## Height test (31 December 2026)
- Files: 02_height_test.ipynb, heights.csv
- Heights: Copernicus DEM GLO-90, via Open-Meteo Elevation API
- Method: each place minus the average of 8 points 1 km around it;
  21 flood places vs 300 random suburbs/neighbourhoods
- Rule set before running: real only if random picks as low < 5%
- Result: flood median +1.0 m, comparison -0.12 m, random 87%.
  No evidence that flooded places sit in dips.
- Limits: coarse heights that can include buildings; sea counts
  as zero; only 21 places
- Code written by Claude (AI), run by me

## Rainfall check (31 December 2026)
- Files: 03_rainfall_check.ipynb, rainfall.csv
- Source: Open-Meteo.com (CC BY 4.0), Copernicus ERA5, daily
  1981-2025, one point at 24.86 N, 67.01 E
- Rule set before running: at least half the newspaper figure
  on 3 of 4 flood days
- Result: failed, 1 of 4 (13%, 59%, 27%, 10%)
- 
## Station check (2 January 2027)
- Files: 05_station_check.ipynb, station_rain.csv
- Source: NOAA GHCN-Daily, station PKM00041780 (Karachi airport)
- Coverage 1981-2025: 11,840 of 16,436 days have a reading
- Rule (same as ERA5): half the newspaper figure on 3 of 4 days
- Result: failed, 0 of 4 (2.0, 28.0, 82.3, 0.3 mm vs
  223.5, 94.7, 200, 170)
- Not yet explained: very low values may be gaps or errors
- Code written by Claude (AI), run by me
- Limits: 4 days only; newspaper figures not checked with the Met
  Office and use different time windows; ERA5 is an area average
- Code written by Claude (AI), run by me


