# Karachi flood risk and rainfall-triggered insurance

Early research. It asks:

1. Which Karachi neighbourhoods look most exposed to flooding, and does that match where it actually flooded?
2. Where should limited drainage money go, and could rainfall-triggered insurance reach flooded people while missing as few as possible?

## Why I’m doing this

Monsoon flooding repeatedly damages homes and livelihoods in Pakistan. Watching relief drives year after year made me realise that emergency aid is critical, but better local data could also help people prepare. That led me to start researching flood risk in Karachi.

## Findings so far

| Test | Result |
|---|---|
| Are reported flood places closer to mapped channels? | No clear difference: median 1,098 m vs 1,109 m for all suburbs and neighbourhoods |
| Do they sit lower than the land 1 km around them? | No evidence: median +1.0 m vs −0.12 m for 300 comparison places |
| Does ERA5 rainfall see the downpours? | Failed the rule set beforehand: 1 of 4 days reached half the newspaper figure (10–59%) |

**Exploratory, after the rainfall test failed:** an insurance trigger using two-day ERA5 rain faces a trade-off.

| Trigger (mm) | Flood days caught | Payouts per year, 1981–2025 |
|---|---|---|
| 16.3 | 4 of 4 | 1.80 |
| 28.3 | 3 of 4 | 1.31 |
| 54.5 | 2 of 4 | 0.49 |

These triggers were taken from the flood days’ own rain values, so this is overfitted and needs testing on other floods.

## Limits

- Flood places come from 5 heavy-rain days in one newspaper (Dawn), so reporting bias is likely.
- Only 21 places could be matched to a single map point, which is a rough stand-in for an area.
- The channel map is volunteer-made and may be incomplete.
- The height and rainfall data are coarse.

## Not built yet

A neighbourhood risk map, a drainage budget tool with sourced costs, an insurance simulator and a web page.

## Files

- `DATA_LOG.md`: sources, methods and limits
- `flood_reports.csv`, `place_locations.csv`: flood reports and their map points
- `compare_channels.py`, `02_height_test.ipynb`, `03_rainfall_check.ipynb`, `04_trigger_tradeoff.ipynb`: the tests

## Credits

Map data © OpenStreetMap contributors (ODbL). Flood reports: Dawn (links in the file). Elevation: Copernicus DEM. Rainfall: Copernicus ERA5. Both accessed through Open-Meteo.com (CC BY 4.0).
