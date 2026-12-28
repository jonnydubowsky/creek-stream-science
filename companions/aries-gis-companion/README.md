# Ecosystem services and GIS companion (clean room)

A clean-room companion that connects Totem, Perceptagon, the watershed-monitoring curriculum and the Norwalk River Site Studio to ecosystem services modeling and GIS information management. It follows the ARIES / k.LAB pattern of semantic observation and model assembly ("observe concept in context") and borrows only the verified useful conventions from the field-tested Deforestation Scanner repository. No code from that repository is copied.

## What it does

1. Semantic GIS layer registry: GeoJSON sub-basins and riparian buffers plus canopy reflectance grids, each with observation concepts, units, CRS, spatial resolution, temporal window and SHA-256.
2. Bitemporal canopy change detection: baseline (2019) vs follow-up (2025) NDVI and NBR with Scene Classification Layer quality gating. Cloudy or shadowed cells are held as unverified proposed claims.
3. Ecosystem services model slot: riparian sediment retention and stormwater turbidity attenuation linked to buffer canopy change, with scale alignment checks (CRS, resolution, season, units) and uncertainty bounds.
4. Totem-compatible outputs: `outputs/totem_provenance_bundle.trig` (five named graphs separating raw observations, proposed claims and reviewer-confirmed claims) and `outputs/creek-ecosystem-companion.db` (SQLite, ready for a `town.dbshare.database` record).

## Run

python3 src/generate_sample_data.py
python3 src/companion.py
python3 -m unittest discover -s tests -v
./start.sh
./stop.sh

`start.sh` picks a free local port and prints the inspector URL. `stop.sh` stops it.

Python standard library only. The optional rdflib parse check runs from `.venv-check` when present.
