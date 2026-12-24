# Use cases: ecosystem services and GIS companion

All examples use the synthetic Creek / Norwalk River riparian watershed scenario shipped in `data/`. Totem is the provenance and knowledge layer that records statements and confirmations inside a user's Dynamic Knowledge Repository. Perceptagon is the separate hardware framework for field sensors.

## 1. Watershed-monitoring stream unit

A stream-science class compares tree cover along a creek between two summers and asks what canopy loss means for water clarity.

- Students open the local inspector and read the canopy change grid: green cells are reviewer-confirmed loss, pale cells are held by a reviewer, and red cells are held because cloud or shadow blocked the view.
- The class runs the request "observe canopy_cover_loss in buffer" and sees 0.44 ha of proposed buffer loss, of which 0.32 ha is reviewer-confirmed.
- Students compare the model-proposed sediment retention change in each sub-basin with the turbidity readings they collected at their stations, and write which claims are observations, which are model estimates, and which a reviewer confirmed.
- Learning outcome: students practice observation-and-measurement semantics and learn why a cloudy image produces a held claim.

## 2. Norwalk River 3D Site Studio GIS layer plug-in

The Norwalk River Site Studio shows a 3D site model. The companion supplies GIS layers and claim layers that the studio can drape over terrain.

- `data/sub_basins.geojson` and `data/riparian_buffer.geojson` give the spatial context polygons in EPSG:4326.
- `outputs/creek-ecosystem-companion.db` holds every grid cell with its longitude, latitude, status, evidence tier, patch and review, so the studio can color cells by claim status.
- `outputs/totem_provenance_bundle.trig` lets the studio link a clicked cell or patch to its raw observations, proposed claim and review decision.
- Plug-in rule: show proposed and held layers in a distinct style from reviewer-confirmed layers.

## 3. NGO or municipal ecosystem services baseline

A watershed group or town office needs a baseline for riparian restoration funding.

- Register the local sub-basin and buffer layers, plus baseline and follow-up canopy grids, in the semantic layer registry with CRS, resolution and time window.
- Run the sediment retention model slot. The scale alignment checks confirm that CRS, resolution, season and units match before any estimate is reported.
- Report each estimate with its uncertainty range, and keep it labeled model-proposed until a reviewer confirms the underlying canopy change.
- Share the SQLite file as a `town.dbshare.database` record for Datasette and ATProto, with the TriG provenance bundle attached.

## Commands

Run the pipeline:

python3 src/generate_sample_data.py
python3 src/companion.py

Run the tests:

python3 -m unittest discover -s tests -v

Start and stop the local inspector:

./start.sh
./stop.sh
