# ARIES-inspired geospatial companion for Creek

The ARIES-inspired geospatial companion turns two summers of creek imagery into a map of canopy change along the banks, then records every result as a claim that a reviewer can confirm or hold. The code lives in [`companions/aries-gis-companion/`](../companions/aries-gis-companion/). It uses only the Python standard library.

## Context

Creek is a classroom stream-science project. Students visit stations along a local river and measure turbidity (how cloudy the water is), conductivity and water temperature. Classroom lessons then include the trees that line the banks, because canopy cover affects shade, soil stability and the sediment that reaches the water.

- **Totem** is the software provenance and knowledge layer. It records what each statement claims and who confirmed it, inside a user's Dynamic Knowledge Repository (DKR), which holds their Totem Persona data and all their knowledge graphs.
- **Perceptagon** is the separate hardware framework: the physical field sensors and monitoring stations.

A class can measure turbidity at its stations, yet the station readings cannot say whether tree cover along the creek changed between two summers. The companion answers that map question. It compares tree cover on a synthetic creek watershed between two dates, links the change to simple estimates of sediment and water clarity, and stores every result so Totem can track each claim from proposed to confirmed.

All data in the companion is synthetic.

## What the app does

1. **Registers GIS layers with observational semantics.** Following the ARIES / k.LAB pattern of semantic observation and model assembly ("observe concept in context"), each layer declares the concept it observes, its units, coordinate reference system (CRS), spatial resolution, time window and SHA-256 checksum. A request such as "observe canopy_cover_loss in buffer" reads the registered layers in their spatial context.
2. **Detects canopy change on a synthetic riparian grid.** The grid is 20 by 30 cells at 20 m resolution, 600 cells in total, covering three sub-basins: upper (SB-UP), middle (SB-MID) and lower (SB-LOW). Each cell carries reflectance values for a 2019 baseline and a 2025 follow-up, plus a Scene Classification Layer (SCL) code that says whether the cell was clear, water, cloud or shadow.
3. **Holds cloudy or shadowed cells as unverified.** A cell that is cloud or shadow in either date is marked held for quality and never counted as canopy loss.
4. **Estimates ecosystem services.** Riparian sediment retention and stormwater turbidity attenuation are linked to buffer canopy change in each sub-basin, with scale alignment checks (CRS, resolution, season, units) and uncertainty bounds. Estimates stay labeled model-proposed.
5. **Exports provenance and a shareable database.** Every result is written to a five-graph W3C TriG provenance bundle and a SQLite file ready for a `town.dbshare.database` record.

## Canopy change on the synthetic grid

| Cell status | Cells | Meaning |
| --- | --- | --- |
| Stable canopy | 539 | Clear in both dates, no canopy loss detected |
| Water | 20 | Creek cells, excluded from change detection |
| Proposed loss | 30 | Canopy loss detected and kept after filtering |
| Held: cloud or shadow | 11 | Blocked view in one of the dates, kept unverified |

The 30 proposed loss cells form three patches:

| Patch | Cells | Area (ha) | In buffer (ha) | What it shows | Review |
| --- | --- | --- | --- | --- | --- |
| `patch:SB-MID:A` | 12 | 0.48 | 0.32 | A diagonal clearing that follows the creek through the middle sub-basin | Confirmed |
| `patch:SB-LOW:A` | 15 | 0.60 | 0.00 | An upland clearing outside the buffer in the lower sub-basin | Confirmed |
| `patch:SB-UP:A` | 3 | 0.12 | 0.12 | Partial loss in the upper buffer | Held |

Reviews record a role only (reviewing teacher or reviewing scientist), the date, the decision and the evidence.

## Why skipping the 3x3 opening speckle filter preserves the riparian clearing

Canopy loss detection often produces speckle: single cells that look changed because of noise. A common cleanup step is a 3x3 morphological opening, which keeps a changed cell only when its whole 3x3 neighborhood is changed. That removes isolated cells, and it also removes any strip that is only one or two cells wide.

A clearing along a meandering creek is exactly such a narrow strip. In the synthetic grid, the middle sub-basin has a diagonal riparian clearing of 12 cells, 8 of them inside the buffer. With the 3x3 opening applied, every one of those cells is erased, and the clearing disappears from the results. A test in the suite checks this case directly.

The companion skips the opening by default. It keeps the raw detections and removes only connected groups smaller than 2 cells, using 8-connected neighbors so diagonal neighbors count as connected. That drops the two isolated speckle cells in the sample data and keeps all 12 cells of the riparian clearing. The opening remains available as an option: set `morphology` to `"open_close"` for imagery where wide clearings matter more than narrow ones.

| Filter | Isolated speckle cells | Diagonal riparian clearing | Default |
| --- | --- | --- | --- |
| Drop connected groups smaller than 2 cells | Removed | Kept, all 12 cells | Yes |
| 3x3 opening, then 2x2 closing | Removed | Erased | No, optional |

## Ecosystem services estimates

| Sub-basin | Buffer area (ha) | Buffer loss (ha) | Sediment retention change (t/yr) | Turbidity attenuation change (points) | Status |
| --- | --- | --- | --- | --- | --- |
| SB-UP | 1.12 | 0.12 | -0.238 | -7.07 | Model-proposed |
| SB-MID | 1.12 | 0.32 | -0.317 | -9.43 | Model-proposed |
| SB-LOW | 0.96 | 0.00 | 0.000 | 0.00 | Model-proposed |

Each estimate carries a 15 percent relative uncertainty range. The four scale alignment checks (CRS, spatial resolution, season, units) pass for every sub-basin in the sample run.

## The five-graph TriG provenance bundle

`outputs/totem_provenance_bundle.trig` is a W3C RDF 1.1 TriG file with five named graphs and 20,044 quads. Splitting the graphs keeps raw observations, proposed claims and reviewer-confirmed claims separate, so Totem can show which statements a reviewer confirmed.

| Named graph | Quads | Contents |
| --- | --- | --- |
| `observations` | 19,800 | Raw reflectance and SCL values for every cell and date |
| `proposed` | 135 | Proposed canopy loss cells, patches and model estimates |
| `confirmed` | 29 | Claims a reviewer confirmed, with the review decision |
| `registry` | 54 | Layer registry with concepts, units, CRS, resolution and checksums |
| `provenance` | 26 | Run metadata, generation time and links between graphs |

## The SQLite export

`outputs/creek-ecosystem-companion.db` is a SQLite file ready for sharing as a `town.dbshare.database` record, which can be listed on dbshare.town and opened in Datasette Lite.

| Table | Rows | Contents |
| --- | --- | --- |
| `_dataset` | 7 | Dataset title, description, license and provenance metadata |
| `layers` | 4 | Registered GIS layers |
| `concepts` | 6 | Observation concepts and units |
| `grid_cells` | 600 | Every cell with longitude, latitude, status, evidence tier, patch and review |
| `held_quality_cells` | 11 | Cells held because of cloud or shadow |
| `change_patches` | 3 | The three canopy loss patches |
| `review_decisions` | 3 | Reviewer decisions by role |
| `ecosystem_service_estimates` | 3 | Sediment retention and turbidity attenuation estimates |
| `scale_alignment_checks` | 4 | CRS, resolution, season and units checks |

## Run it locally

From the repository root:

cd companions/aries-gis-companion
python3 src/generate_sample_data.py
python3 src/companion.py
python3 -m unittest discover -s tests -v
./start.sh

`start.sh` regenerates the synthetic data, runs the companion, builds a local inspector page and serves it on a free local port. It prints the inspector URL. To stop the inspector:

./stop.sh

The test suite has 46 tests. The optional rdflib parse check runs when a `.venv-check` environment with rdflib is present, and the clean-room source comparison runs when the audited repository clone is present under `audit/`.

## Files

| Path | Contents |
| --- | --- |
| [`README.md`](../companions/aries-gis-companion/README.md) | Short overview and commands |
| [`USE-CASES.md`](../companions/aries-gis-companion/USE-CASES.md) | Classroom, 3D site studio and watershed baseline use cases |
| [`src/generate_sample_data.py`](../companions/aries-gis-companion/src/generate_sample_data.py) | Writes the synthetic grids, polygons and reviews to `data/` |
| [`src/companion.py`](../companions/aries-gis-companion/src/companion.py) | Registry, change detection, estimates, TriG and SQLite exports |
| [`src/build_inspector.py`](../companions/aries-gis-companion/src/build_inspector.py) | Builds the local inspector page in `inspector/` |
| [`tests/test_companion.py`](../companions/aries-gis-companion/tests/test_companion.py) | 46 automated tests |
| [`start.sh`](../companions/aries-gis-companion/start.sh), [`stop.sh`](../companions/aries-gis-companion/stop.sh) | Start and stop the local inspector |
