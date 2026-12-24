# Worked example: section 06 of the GIS companion field test

Source page: [Ecosystem Services and GIS Companion, Deforestation Scanner Field Test](https://aries-gis-companion-v1.shuriq-concept-space.pages.dev/)
Section: [Section 06, Synthetic watershed run](https://aries-gis-companion-v1.shuriq-concept-space.pages.dev/#c06)

## What section 06 reports

Section 06 is titled "The synthetic run flags 30 cells as proposed canopy loss and holds 11 cloudy or shadowed cells." It reports one run of a clean-room GIS companion on a synthetic riparian watershed scenario.

**Scenario.** A synthetic Creek / Norwalk River riparian watershed: a 20 by 30 grid of 20 m cells (600 cells) across upper, middle, and lower sub-basins, with a baseline in summer 2019 and a follow-up in summer 2025. The page states that all values are synthetic sample data.

**Sub-basin results**

| Sub-basin | Cells | Proposed loss (ha) | Confirmed loss (ha) | Buffer loss (ha) | Held cells |
|---|---|---|---|---|---|
| SB-LOW | 180 | 0.60 | 0.60 | 0.00 | 5 |
| SB-MID | 210 | 0.48 | 0.48 | 0.32 | 5 |
| SB-UP | 210 | 0.12 | 0.00 | 0.12 | 1 |

**Patch reviews**

| Patch | Sub-basin | Area (ha) | In buffer (ha) | Review |
|---|---|---|---|---|
| patch:SB-UP:A | SB-UP | 0.12 | 0.12 | held |
| patch:SB-MID:A | SB-MID | 0.48 | 0.32 | confirmed |
| patch:SB-LOW:A | SB-LOW | 0.60 | 0.00 | confirmed |

The middle sub-basin patch is a riparian clearing confirmed after a classroom field walk. The lower sub-basin patch is an upland clearing outside the buffer. The upper sub-basin patch is partial loss that a reviewer held for a revisit.

**Ecosystem services model slot.** The slot estimates riparian sediment retention from the share of buffer cells with canopy, then links retention to stormwater turbidity attenuation. Its parameters are illustrative teaching values, and the page states that they are not calibrated to the Norwalk River. The uncertainty range starts at 15 percent for parameters and widens with the share of held buffer cells.

| Sub-basin | Buffer canopy 2019 | Buffer canopy 2025 | Retention change (t/yr) | Uncertainty range (t/yr) | Turbidity attenuation change (pct) | Status |
|---|---|---|---|---|---|---|
| SB-LOW | 1.00 | 1.00 | +0.000 | +0.000 to +0.000 | +0.00 | model proposed |
| SB-MID | 1.00 | 0.71 | -0.317 | -0.364 to -0.269 | -9.43 | model proposed |
| SB-UP | 1.00 | 0.79 | -0.238 | -0.273 to -0.202 | -7.07 | model proposed |

**Scale alignment checks**

| Check | Result | Detail |
|---|---|---|
| crs | passed | model EPSG:4326; inputs EPSG:4326 |
| spatial resolution | passed | model accepts 10 to 30 m; inputs 20.0, 20.0 m |
| temporal window | passed | model season 06-01 to 09-30; input windows 2019-07-01/2019-08-31 and 2025-07-01/2025-08-31 |
| units | passed | canopy_cover_loss [ha], canopy_vegetation_index [1] |

## Anatomy of the inquiry in section 06

| Part of the inquiry | Where section 06 shows it |
|---|---|
| Bounded question | Did canopy change between the 2019 baseline and the 2025 follow-up, and where, inside a named grid, named sub-basins, and named seasons? |
| Stated inputs | 600 cells of 20 m, three sub-basins, two summer windows, and a label that every value is synthetic |
| Separated result types | Proposed loss, reviewer-confirmed loss, held cells, and model-proposed estimates each have their own column or status |
| Checks with pass criteria | Four scale alignment checks, each with the model requirement and the input value side by side |
| Stated limits | Illustrative, uncalibrated model parameters, and an uncertainty range that widens with held cells |
| Reproducible record | Section 05 lists the commands that regenerate the data and run the companion, and section 07 lists the TriG and SQLite outputs and the 46 of 46 test result |

## Mapping the page onto the Field Test protocol

| Field Test step | Where the page shows it | What the page records |
|---|---|---|
| 1. Primary source audit | Section 01, Sources audited | Repository, MIT license, language, creation and last push dates, 79 commits, imagery source, reference data, tests, and live site status for Deforestation Scanner, plus the k.LAB concepts from the ARIES technical note |
| 2. Knowledge-graph and gap analysis | Section 09, Knowledge graph metrics | Two graphs (`deforestation-aries-source-20261224` and `deforestation-aries-totem-extract-20261224`) with node, edge, statement, modularity, and cluster counts, and four research questions from structural gaps |
| 3. Subsystem comparison and scored verdict | Sections 02, 03, and 04 | Eleven subsystems marked exists, partial, or missing; verdict INSPIRE; cost Low, performance Good for its scope, novelty Moderate; seven conventions borrowed and four items skipped, including the 3x3 opening that removed the narrow riparian clearing |
| 4. Local runnable verification | Sections 05, 06, and 07 | A companion written in the Python standard library, the layer registry with SHA-256 hashes, the section 06 run, a TriG bundle of 20,044 quads in five graphs, a SQLite export, and 46 of 46 tests passed |
| 5. Claim-backed educational writeup | Sections 08 and 10 | Three use cases, and six claims (CLM-1 to CLM-6) each with evidence and confidence |
| 6. Structured handoff | Page footer line of section 10 | Verdict INSPIRE, the sources, and spend of $0 |

## Claims tied to section 06

| Claim | Statement | Evidence | Confidence |
|---|---|---|---|
| CLM-4 | A 3x3 opening removed the synthetic riparian clearing that follows the channel. | Companion run with morphology set to open_close: 0 middle-basin loss cells | High for the synthetic case |
| CLM-5 | The companion keeps raw observations, proposed claims and confirmed claims in separate TriG graphs and SQLite statuses. | rdflib parse: 20,044 quads in 5 graphs; SQLite integrity ok | High |
| CLM-6 | The sediment retention estimates are illustrative and uncalibrated. | Model slot basis note | High |

## Commands that reproduce the run

Section 05 lists these commands:

```
python3 src/generate_sample_data.py
python3 src/companion.py
python3 -m unittest discover -s tests -v
./start.sh
./stop.sh
```

## Questions for discussion

1. Which sentence in section 06 states a result, and which sentence states a limit on that result?
2. Why does the page keep proposed loss, confirmed loss, and held cells in separate columns?
3. What would a reader need in order to rerun the scenario and get the same 30 proposed loss cells?
4. Which Field Test step produced the decision to skip the 3x3 opening, and which step tested it?
5. How would the verdict change if the comparison stack already had canopy change detection?
