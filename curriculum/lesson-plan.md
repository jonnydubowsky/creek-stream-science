# Watershed-Monitoring Lesson Plan: UConn CLEAR Watershed Data in the Ontology Design

Updated December 28, 2026. Worked water-quality readings come from public Norwalk River records collected by Save the Sound (Water Quality Portal, published in https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail). [UConn CLEAR](https://s.uconn.edu/wshedtool) basin values are real records from the public Local Watershed Assessment Tool. Classroom fieldwork has not launched yet; review steps and counterfactual scenarios illustrate the workflow students will follow. Web edition: [watershed-lesson-plan.pages.dev](https://watershed-lesson-plan.pages.dev/).

## Where the lesson starts

In watershed-monitoring fieldwork, students log water clarity, temperature, dissolved oxygen and canopy cover at stations along a local stream, then check the records on school hardware. The open watershed-monitoring curriculum and public stream dataset support that monitoring loop. Perceptagon is the sensor hardware framework that produces the readings. Totem is the separate provenance and knowledge layer: it records what each statement claims and who confirmed it inside a student's Dynamic Knowledge Repository (DKR), which holds their Totem Persona data and knowledge graphs.

This plan adds one more source to that loop: [UConn CLEAR's Local Watershed Assessment Tool](https://s.uconn.edu/wshedtool). CLEAR scores 4,363 Connecticut local basins from 1 m NOAA C-CAP land cover (2016 imagery). Each basin is split into the upland watershed and the 100-foot riparian zone, and each zone's land cover is simplified to Natural, Impervious and Ag-like. The upland gives the Watershed Condition Index (WCI), the buffer gives the Buffer Condition Index (BCI), and the two combine into the weighted Combined Condition Index (CCI). CCI sets a Recovery Category: Conservation at CCI 0.75 or higher, Recovery from 0.43 to below 0.75, Mitigation below 0.43. The Nitrogen Enrichment Factor (EF) compares expected nitrogen load with a fully natural baseline, where 1 means natural. CLEAR calibrated CCI against CT DEEP's Macroinvertebrate Multi-metric Index (MMI), 160 samples from 144 sites.

The ontology design that joins these sources is `schemas/uconn-clear-totem-ontology.ttl` (202 triples, GeoSPARQL, SOSA/SSN, PROV-O, nanopublications, ARIES source and sink roles). Local terms use the prefix `cw:`. Design notes are in `schemas/uconn-clear-totem-ontology.md`.

## Four-stage spine

The unit follows the four stages of CLEAR's tool: Story Map, CCI Dashboard, Scenario Builder, Strategies.

| Unit | CLEAR stage | Core ontology terms | Real CLEAR data used | Student deliverable |
|---|---|---|---|---|
| 1. Basin context and story map | Story Map | `geo:Feature`, `geo:sfWithin`, `cw:MajorBasin` > `cw:RegionalBasin` > `cw:SubregionalBasin` > `cw:LocalBasin`, `cw:UplandWatershed`, `cw:RiparianZone100ft` | 82 local basins: Norwalk River `7300-*` (47), Silvermine River `7302-*` (27), Comstock Brook `7301-*` (5), Connecticut River `4000-40`, `4000-42`, `4000-44` | Basin locator card with the hierarchy chain and the two zone areas |
| 2. Baseline inspection and ground-truth field loop | CCI Dashboard | `sosa:Observation`, `sosa:FeatureOfInterest`, `sosa:madeBySensor`, `cw:LandCoverShareObservation`, `cw:ConditionIndexObservation`, `cw:ClassroomStreamObservation` | Land-cover shares, WCI, BCI, CCI, EF, `tn_tons`, MMI calibration | Joined station record: CLEAR baseline beside confirmed Perceptagon readings, plus a discrepancy flag |
| 3. Counterfactual scenario lab | Scenario Builder | `cw:ScenarioRun` (`prov:Activity`), `prov:used`, `cw:PressureSource`, `cw:BufferSink`, `cw:EcosystemServiceFlow` | Scenario inputs: impervious and Ag-like change in upland and riparian zones | Scenario log with parameters and predicted WCI, BCI, CCI, EF and category |
| 4. Signed provenance and municipal strategies | Strategies | `prov:Entity`, `prov:Activity`, `np:Nanopublication`, `cw:ConfirmationAssertion`, `cw:recoveryCategory` | Recovery Category and CLEAR strategy text per tier; town layer counts | Signed Totem DKR bundle and a one-page strategy brief |

Suggested length: four units of two class periods each (about 90 minutes per period), with an optional field day in Unit 2.

## The worked station

The worked station is Save the Sound station `STS-NWH-I-01` ("Norwalk Harbor, CT") in the public `norwalk-river-valley-trail` dataset (https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail), at coordinates 41.11738, -73.41105. A point-in-polygon check against the [UConn CLEAR](https://s.uconn.edu/wshedtool) basin polygons places `STS-NWH-I-01` inside local basin `7300-00-3-R8`, about 0.065 km (65 m) from the basin boundary. That join is recorded in `examples/creek-clear-classroom.db` (`stations.basin_uid`).

| Field | 7300-00-3-R8 |
|---|---|
| Hierarchy | Southwest Coast > Norwalk > Norwalk River > 7300-00-3-R8 |
| Basin acres | 1,359.61 (upland 1,264.39, riparian 57.10, waterbody 38.12) |
| Upland Natural / Impervious / Ag-like | 19.77% / 61.34% / 18.89% |
| Riparian Natural / Impervious / Ag-like | 58.81% / 33.98% / 7.22% |
| WCI / BCI / CCI | 0.04 / 0.19 / 0.05 |
| Recovery Category | Mitigation |
| Nitrogen EF / tn_tons | 13.83 / 9.14 |

Comparison basins for the same units:

| Basin | Sub-region | CCI | Category | EF | Why it is in the lesson |
|---|---|---|---|---|---|
| 7300-02 | Norwalk River | 0.47 | Recovery | 4.38 | Upland WCI 0.35 with a stronger buffer, BCI 0.70 |
| 7300-00-2-L2 | Norwalk River | 0.84 | Conservation | 1.59 | Riparian zone 100% natural |
| 7302-04 | Silvermine River | 0.44 | Recovery | 4.75 | Largest Silvermine basin, 1,649.32 acres |
| 7302-15 | Silvermine River | 0.26 | Mitigation | 7.78 | Silvermine contrast case |
| 4000-40 | Connecticut River | 0.64 | Recovery | 2.75 | Basin used in the ontology example |
| 4000-42 | Connecticut River | 0.59 | Recovery | 3.15 | Upland WCI 0.38, buffer BCI 0.93 |
| 4000-44 | Connecticut River | 0.84 | Conservation | 1.59 | Conservation reference |

Across the 82 selected basins: 41 Mitigation, 39 Recovery, 2 Conservation. Across all 4,363 Connecticut basins: 1,243 Conservation, 1,739 Recovery, 1,381 Mitigation.

Town layer (CLEAR `basinCCI_byTown`): the town of Norwalk has 42 basins, 41 of them Mitigation and 1 Recovery; 98.34% of town acres fall in Mitigation basins.

---

## Unit 1. Basin context and story map

**CLEAR stage:** Story Map. **Periods:** 2.

**Learning objectives**
- Locate the school's monitoring station inside the Connecticut basin hierarchy.
- Explain why CLEAR separates the upland watershed from the 100-foot riparian zone.
- Write the hierarchy and zone split as GeoSPARQL statements.

**Ontology terms:** `geo:Feature`, `geo:Geometry`, `geo:sfWithin`, `cw:MajorBasin`, `cw:RegionalBasin`, `cw:SubregionalBasin`, `cw:LocalBasin`, `cw:UplandWatershed`, `cw:RiparianZone100ft`, `cw:Municipality`, `cw:areaAcre`.

**Data:** CLEAR fields `basin_uid`, `major`, `regional`, `subregion`, `a_ws`, `a_wci`, `a_bci`, `a_wbd`; public station coordinates from Save the Sound station `STS-NWH-I-01` in `norwalk-river-valley-trail`.

**Activities**
1. Read the CLEAR Story Map idea: land cover, and especially the streamside corridor, drives water quality.
2. Find the station's basin with a point-in-polygon check (worked result: `STS-NWH-I-01` in `7300-00-3-R8`).
3. Build the chain: `7300-00-3-R8` `geo:sfWithin` Norwalk River `geo:sfWithin` Norwalk `geo:sfWithin` Southwest Coast.
4. Check the area rule `a_ws = a_wci + a_bci + a_wbd` for three basins (for `7300-00-3-R8`: 1,264.39 + 57.10 + 38.12 = 1,359.61).
5. Compare one Norwalk River basin, one Silvermine River basin and one Connecticut River basin by zone areas.

**Deliverable:** a basin locator card: station, basin ID, hierarchy chain, zone acres, and the GeoSPARQL snippet.

**Rubric (12 points)**

| Criterion | 3 | 2 | 1 |
|---|---|---|---|
| Station to basin join | Correct basin with the join method stated | Correct basin, method missing | Wrong or missing basin |
| Hierarchy chain | All four levels in order with `geo:sfWithin` | Three levels correct | Fewer than three levels |
| Zone split | Upland, riparian and waterbody acres given and area rule checked | Zones named, area rule unchecked | Zones confused |
| Comparison | Three basins compared with one clear observation | Two basins compared | One basin only |

---

## Unit 2. Baseline inspection and ground-truth field loop

**CLEAR stage:** CCI Dashboard. **Periods:** 2, plus an optional field day.

**Learning objectives**
- Read CLEAR's top-down baseline for a basin: land-cover shares, WCI, BCI, CCI, EF, `tn_tons` and the Recovery Category.
- Recompute WCI and BCI from land-cover acres with the weighted formula.
- Record bottom-up Perceptagon readings as SOSA observations at a station inside the basin.
- Separate confirmed readings from rejected readings before comparing them with the baseline.

**Ontology terms:** `sosa:Observation`, `sosa:FeatureOfInterest`, `sosa:observedProperty`, `sosa:madeBySensor`, `sosa:Platform`, `cw:naturalShare`, `cw:imperviousShare`, `cw:agLikeShare`, `cw:watershedConditionIndex`, `cw:bufferConditionIndex`, `cw:combinedConditionIndex`, `cw:nitrogenEnrichmentFactor`, `cw:waterClarity`, `cw:waterTemperature`, `cw:dissolvedOxygen`, `cw:canopyCover`, `cw:macroinvertebrateMMI`.

**Formulas (CLEAR webinar weights; WCI and BCI verified by recomputation across all 4,363 basins)**
- WCI = N / (N + 2 AL + 7 IC), upland acres of Natural, Ag-like and Impervious.
- BCI = N / (N + 2 AL + 7 IC), riparian acres.
- CCI combines WCI and BCI. The combination rule is unpublished; the inferred piecewise rule matches stored CCI within 0.01 for 97.4% of basins.
- Recovery Category: Conservation at CCI 0.75 or higher, Recovery from 0.43, Mitigation below 0.43.

**Data:** [UConn CLEAR](https://s.uconn.edu/wshedtool) baseline for `7300-00-3-R8` and the comparison basins; 8 paired surface (0.5 m) public readings at Save the Sound station `STS-NWH-I-01` from 2023-09-15 to 2024-10-11 (turbidity 1.45 to 4.93 NTU, water temperature 13.20 to 26.96 deg C, dissolved oxygen 4.24 to 9.09 mg/L, published in `norwalk-river-valley-trail`). Canopy cover is absent from the public Water Quality Portal records and is a field measurement students will take.

**Activities**
1. Pull the CLEAR baseline for the station's basin and record it as SOSA observations on the upland, the riparian zone and the basin.
2. Recompute WCI and BCI for `7300-00-3-R8` and `4000-42`; compare with stored values (within 0.005).
3. Log field readings with the Perceptagon sensors, with units and method.
4. Walk through the Totem review workflow the class will use on student-collected Perceptagon readings, keeping rejected faults in the audit log and out of summaries. In the worked public Save the Sound series at `STS-NWH-I-01` (2023-09-15 to 2024-10-11), surface turbidity ranges from 1.45 to 4.93 NTU.
5. Compare confirmed readings with the baseline and write a discrepancy flag (Workflow 2).

**Instructional discrepancy flag example:** DF-01 for `7300-00-3-R8` illustrates a proposed `consistent_with_baseline` flag. Save the Sound surface turbidity at `STS-NWH-I-01` ranged from 1.45 to 4.93 NTU across 8 sampling dates (2023-09-15 to 2024-10-11) in a basin whose 2016 [UConn CLEAR](https://s.uconn.edu/wshedtool) land cover gives CCI 0.05. Low dry-weather turbidity leaves the land-cover category in place, because CCI was calibrated to macroinvertebrate condition. Storm-event readings and field canopy measurements that students collect will test for change since 2016.

**Deliverable:** a joined station record (CLEAR baseline beside confirmed readings) and one discrepancy flag with evidence.

**Rubric (12 points)**

| Criterion | 3 | 2 | 1 |
|---|---|---|---|
| Baseline reading | All indices, shares and category recorded with units | Most values recorded | Baseline incomplete |
| Index recomputation | WCI and BCI recomputed within 0.005 | One index within tolerance | Neither within tolerance |
| Observation modeling | Readings typed as SOSA observations with station, property, sensor, time and unit | Most SOSA links present | Readings left as plain numbers |
| Review and flag | Rejected readings excluded; flag cites evidence and a flag type | Review applied, flag evidence thin | Rejected readings used |

---

## Unit 3. Counterfactual scenario lab

**CLEAR stage:** Scenario Builder. **Periods:** 2.

**Learning objectives**
- Set up a land-cover change scenario with CLEAR's four inputs: impervious and Ag-like change in the upland and in the riparian zone.
- Predict how WCI, BCI, CCI, EF and the Recovery Category move.
- Explain the result with ARIES source and sink roles: the upland as a pressure source, the 100-foot buffer as a filtering sink.

**Ontology terms:** `cw:ScenarioRun` (subclass of `prov:Activity`), `prov:used`, `prov:wasGeneratedBy`, `prov:wasDerivedFrom`, `cw:PressureSource`, `cw:BufferSink`, `cw:EcosystemServiceFlow`.

**Method note:** scenario results below use the formulas inferred from the 4,363 published CLEAR records. CLEAR's Scenario Builder task ("Land Use Decision Support v4") is the reference; classes can check a scenario there.

**Worked scenarios**

| Scenario | Basin | Change (acres) | WCI | BCI | CCI | EF | Category |
|---|---|---|---|---|---|---|---|
| SC-01 baseline (stored CCI 0.05) | 7300-00-3-R8 | none | 0.041 | 0.189 | 0.047 | 13.96 | Mitigation |
| SC-02 restore 100-ft buffer to natural | 7300-00-3-R8 | riparian impervious -19.40, Ag-like -4.12 | 0.041 | 1.000 | 0.080 | 12.76 | Mitigation |
| SC-03 10% of upland impervious to natural | 7300-00-3-R8 | upland impervious -77.56 | 0.058 | 0.189 | 0.065 | 13.27 | Mitigation |
| SC-04 add 10 acres upland impervious | 7300-00-3-R8 | upland impervious +10 | 0.039 | 0.189 | 0.044 | 14.05 | Mitigation |
| SC-05 buffer restored plus 30% upland impervious converted | 7300-00-3-R8 | upland impervious -232.67, riparian as SC-02 | 0.101 | 1.000 | 0.192 | 9.36 | Mitigation |
| SC-06 restore 100-ft buffer to natural | 7300-02 | riparian impervious -7.55, Ag-like -8.95 | 0.346 | 1.000 | 0.573 | 3.30 | Recovery |
| SC-07 half of upland impervious to natural | 4000-42 | upland impervious -37.44 | 0.564 | 0.932 | 0.771 | 1.92 | Conservation |
| SC-08 add 10 acres upland impervious | 4000-42 | upland impervious +10 | 0.346 | 0.932 | 0.549 | 3.52 | Recovery |

**Reading the results:** in `7300-00-3-R8`, restoring the whole buffer lifts CCI from 0.047 to 0.080, because the upland is 61.34% impervious and holds WCI at 0.041. Buffer restoration helps most where the upland is in better shape: in `7300-02` it lifts CCI from 0.47 to 0.573. In `4000-42`, where the buffer is already 99.06% natural, converting half the upland impervious cover moves the basin from Recovery (0.59) to Conservation (0.771).

**Activities**
1. Run SC-02 to SC-05 for the station's basin and record each run as a `cw:ScenarioRun` that used the current `cw:BasinAssessment`.
2. Run one scenario for a comparison basin.
3. Write two sentences on the source and sink roles behind the result.

**Deliverable:** a scenario log with parameters, predicted values, category and the ARIES reading.

**Rubric (12 points)**

| Criterion | 3 | 2 | 1 |
|---|---|---|---|
| Scenario setup | Four change inputs stated in acres with signs | Inputs stated, signs unclear | Inputs missing |
| Computation | Managed WCI, BCI, CCI, EF and category correct | One value off | Several values off |
| Provenance | Each run recorded as a `prov:Activity` linked to the current assessment | Run recorded without links | Run unrecorded |
| ARIES reading | Source and sink roles explain the result with basin numbers | Roles named without numbers | Roles missing |

---

## Unit 4. Signed provenance and municipal action strategies

**CLEAR stage:** Strategies. **Periods:** 2.

**Learning objectives**
- Package observations, scenario runs and discrepancy flags as append-only Totem DKR statements.
- Keep proposed claims separate from confirmed claims.
- Match a basin's Recovery Category to CLEAR's strategy tier and write a brief for municipal or NEMO review.

**Ontology terms:** `prov:Entity`, `prov:Activity`, `prov:wasDerivedFrom`, `prov:wasAttributedTo`, `np:Nanopublication`, `np:hasAssertion`, `np:hasProvenance`, `np:hasPublicationInfo`, `cw:ConfirmationAssertion`, `cw:recoveryCategory`.

**CLEAR strategy tiers (CLEAR webinar)**
- Conservation (CCI 0.75 or higher): watershed health is likely good; protect it with land conservation and riparian protection.
- Recovery (0.43 to below 0.75): likely impaired; improve it with conservation, reforesting key areas and riparian restoration.
- Mitigation (below 0.43): likely significantly impaired; emphasize restoration in the riparian zone and projects such as those that increase urban tree canopy.

**Activities**
1. Assemble the bundle: `curriculum/sample-classroom-bundle.jsonld` and `curriculum/sample-classroom-bundle.trig`, which join `STS-NWH-I-01` to `7300-00-3-R8`, carry 24 public Save the Sound observations (8 dates across turbidity, water temperature and dissolved oxygen), four modeled scenario runs, instructional proposed flag DF-01, proposed brief SB-01 and an unsigned proposed nanopublication.
2. Walk through how a reviewing scientist will record confirmations and rejections as a signed Totem nanopublication once students collect classroom readings.
3. Write the strategy brief for the station's basin (SB-01, Mitigation) and compare it with SB-02 (7300-02, Recovery) and SB-03 (4000-44, Conservation).
4. Prepare the sanitized SQLite export for ATProto and dbshare.town (Workflow 4). Publishing needs a separate go-ahead.

**Deliverable:** the bundle files, the confirmation record, and a one-page strategy brief.

**Rubric (12 points)**

| Criterion | 3 | 2 | 1 |
|---|---|---|---|
| Bundle validity | JSON-LD and TriG parse; every basin, station and observation IRI resolves | Parses with minor link gaps | Does not parse |
| Proposed vs confirmed | Proposed flags and briefs kept separate from the confirmation | Mostly separated | Mixed |
| Privacy | Roles only, approximate coordinates, data-status label kept | One privacy item missed | Personal names or exact coordinates |
| Strategy brief | Category, CLEAR strategy text, scenario evidence and audience stated | Three of four stated | Fewer than three |

---

## Links to existing watershed-monitoring materials

| Existing material | Where it fits |
|---|---|
| [Live lesson plan](https://watershed-lesson-plan.pages.dev/) | Web edition of this plan |
| [Stream Science Lab](https://stream-science-lab.pages.dev/), Lab 02 four-stage field pipeline | Unit 2 intake and review |
| [Stream Science Lab](https://stream-science-lab.pages.dev/), Lab 03 reach forecaster with bank buffers | Unit 3 buffer discussion |
| [Stream Science Lab](https://stream-science-lab.pages.dev/), Lab 06 publishing sandbox | Unit 4 bundle and dry-run publishing |
| `creek-stream-science` schemas and RFC 003 (site records, coordinate privacy) | Workflows 1 and 4 |
| GIS companion ([ARIES GIS inspector](https://aries-gis-inspector.pages.dev/), [GIS tile viewer](https://gis-tile-viewer.pages.dev/)) | Units 1 to 3 basin inspection and scenarios |
| Cybernetic AI Portfolio Builder, Modules 2 and 3 | Unit 2 telemetry intake, Unit 4 provenance |
| [Cybernetic AI research paper](https://cybernetic-ai-paper.pages.dev/) | Closed-loop sensing, review and provenance |

## Files in this repository

| File | Contents |
|---|---|
| `curriculum/lesson-plan.md` | This plan |
| `curriculum/workflows.md` | Four operational workflows |
| `curriculum/sample-classroom-bundle.jsonld`, `curriculum/sample-classroom-bundle.trig` | Worked bundle for Save the Sound station STS-NWH-I-01 and UConn CLEAR basin 7300-00-3-R8 |
| `examples/creek-clear-classroom.db`, `schemas/creek-clear-classroom.sql` | Joined SQLite dataset and schema |
| `schemas/uconn-clear-totem-ontology.ttl` | Machine-readable ontology |
| `schemas/uconn-clear-totem-ontology.md` | Schema and ontology design notes |
