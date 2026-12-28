# Watershed and Data Workflows: UConn CLEAR Data in the Ontology Design

Updated December 28, 2026. Companion to `lesson-plan.md`. UConn CLEAR values (https://s.uconn.edu/wshedtool) are real records from the public CLEAR basin layer (https://clear-gis.uconn.edu/arcgis/rest/services/WatershedMetrics/CCI_basin_CT/MapServer/2). Worked water-quality readings are real public records from Save the Sound station `STS-NWH-I-01` (Water Quality Portal, published in https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail). Review confirmations and scenarios illustrate the workflow students will follow once classroom fieldwork begins.

In watershed-monitoring fieldwork, students log water clarity, temperature, dissolved oxygen and canopy cover at stations along a local stream, then check the records on school hardware. The open watershed-monitoring curriculum and public stream dataset support that loop. Perceptagon is the sensor hardware. Totem is the provenance and knowledge layer that records statements and confirmations inside a student's Dynamic Knowledge Repository (DKR). These four workflows carry each reading from the field sheet to a signed record joined with the station's [UConn CLEAR](https://s.uconn.edu/wshedtool) local basin.

| Workflow | Starts with | Ends with | Units |
|---|---|---|---|
| 1. Field-to-ontology intake | Perceptagon sensor log | Totem DKR confirmation of a joined station record | 1, 2 |
| 2. Baseline vs ground-truth discrepancy | Confirmed readings and CLEAR baseline | Proposed discrepancy flag, then signed delta claim | 2, 4 |
| 3. Scenario to strategy | Classroom counterfactual run | Municipal strategy brief | 3, 4 |
| 4. Open data and reproducibility | Joined SQLite tables | Sanitized export for ATProto / dbshare.town and TriG / nanopublication bundle | 4 |

## Workflow 1. Field-to-ontology intake

**Steps**
1. **Log.** The field team records each Perceptagon reading on the field sheet: station, time, property, value, unit, method.
2. **Store.** Enter readings into the local SQLite tables (the long-format `classroom_observations` table alongside `stations` and `clear_basins`).
3. **Schema check.** Reject rows with a missing unit, a non-ISO time, an unknown station, or a property outside the allowed list.
4. **Locate.** Find the station's CLEAR basin with a point-in-polygon test on the CLEAR basin polygons, and store it in `stations.basin_uid`.
5. **Join.** Link the station to the basin as `sosa:Platform` `geo:sfWithin` `cw:LocalBasin`, and write each reading as a `cw:ClassroomStreamObservation`.
6. **Review.** A reviewing scientist confirms or rejects each reading; the decision is stored in `review_decisions`.
7. **Confirm.** Totem records the review as a nanopublication in the DKR, with confirmed and rejected reading IDs.

**Field-to-ontology mapping**

| Source field | SQLite column | Ontology statement |
|---|---|---|
| Station ID | `stations.station_id` | `cd:station/STS-NWH-I-01 a cw:StreamStation, geo:Feature` |
| Station coordinates | `stations.latitude`, `longitude` | Used for the join only; published as approximate (RFC 003) |
| Basin join | `stations.basin_uid` | `cd:station/STS-NWH-I-01 geo:sfWithin cd:basin/7300-00-3-R8` |
| Reading ID | `classroom_observations.source_reading_id` | `dct:identifier` on the observation |
| Turbidity (NTU) | `observed_property = 'waterClarity'` | `sosa:observedProperty cw:waterClarity` |
| Water temperature (C) | `observed_property = 'waterTemperature'` | `sosa:observedProperty cw:waterTemperature` |
| Dissolved oxygen (mg/L) | `observed_property = 'dissolvedOxygen'` | `sosa:observedProperty cw:dissolvedOxygen` |
| Canopy cover (%) | `observed_property = 'canopyCover'` | `sosa:observedProperty cw:canopyCover` |
| Conductivity (uS/cm) | `observed_property = 'specificConductance'` | `sosa:observedProperty cw:specificConductance` |
| Method | `classroom_observations.made_by_sensor` | `sosa:madeBySensor cd:sensor/Perceptagon`, `cw:method` |
| Sample time | `classroom_observations.observed_at` | `sosa:resultTime` |
| Review status | `review_decisions.status` | `cw:reviewStatus`; confirmation in `cw:ConfirmationAssertion` |

**Validation checks**
- Every `classroom_observations.station_id` exists in `stations`.
- Every station has one `basin_uid` that exists in `clear_basins`.
- Units match the property: NTU, CEL, mg/L, percent, uS/cm.
- Rejected readings stay in the record with `cw:reviewStatus "rejected"` and are left out of summaries.
- Worked result: Save the Sound station `STS-NWH-I-01` joins to `7300-00-3-R8` by point-in-polygon check (0.065 km from boundary); 8 paired 0.5 m sampling dates (2023-09-15 to 2024-10-11) give 24 observations (turbidity in NTU, water temperature in deg C, dissolved oxygen in mg/L). Canopy cover is not in the public WQP records and will be collected by students in the field.

**Sample JSON-LD observation**

```json
{
  "@id": "https://creek.example/data/obs/OBS-08-turbidity",
  "@type": ["sosa:Observation", "cw:PublicStreamObservation"],
  "sosa:hasFeatureOfInterest": {"@id": "https://creek.example/data/station/STS-NWH-I-01"},
  "sosa:observedProperty": {"@id": "https://creek.example/watershed/waterClarity"},
  "sosa:hasSimpleResult": 1.72,
  "cw:unit": {"@id": "http://qudt.org/vocab/unit/NTU"},
  "sosa:resultTime": {"@value": "2024-10-11T09:22:00", "@type": "xsd:dateTime"},
  "sosa:madeBySensor": "Save the Sound field sonde (0.5 m depth, Water Quality Portal)",
  "cw:wqpActivityId": "STS-aae8df1a716c5e8a11572d93436fdd"
}
```

## Workflow 2. Baseline vs ground-truth discrepancy

**Steps**
1. **Baseline.** Read the CLEAR record for the station's basin: `wgt_cci`, `policy`, `ef`, `p_wci_ic`, `p_bci_nat`, `p_bci_ic`.
2. **Ground truth.** Summarize confirmed classroom readings only: turbidity range, temperature range, dissolved oxygen, canopy cover.
3. **Field canopy check.** Compare observed riparian canopy cover with CLEAR's `p_bci_nat` for the same buffer. A large gap is a candidate for land-cover drift since the 2016 imagery.
4. **Classify.** Assign one flag type: `consistent_with_baseline`, `possible_landcover_drift`, `field_check_needed`, `data_quality_hold`.
5. **Propose.** Store the flag in `discrepancy_flags` with `claim_status = 'proposed'` and its evidence.
6. **Confirm.** A reviewer confirms, holds or rejects the flag. Totem records the decision as a signed delta claim in the DKR; the proposed flag stays in the record.

**Mapping**

| Item | Ontology statement |
|---|---|
| CLEAR baseline | `cd:assessment/<basin_uid> a cw:BasinAssessment`, derived from WCI and BCI observations |
| Confirmed readings | `cw:ClassroomStreamObservation` with `cw:reviewStatus "confirmed"` |
| Flag | `cd:flag/<flag_id> a prov:Entity`; `prov:wasDerivedFrom` the assessment and the confirmed observations |
| Delta claim | `cw:ConfirmationAssertion` with `cw:confirms` pointing at the flag, inside `np:hasAssertion` |

**Validation checks**
- Only confirmed readings feed the summary.
- The flag names the basin, station, flag type and evidence.
- A flag never edits the CLEAR baseline; it is a separate `prov:Entity`.
- Drift claims need a canopy or land-cover observation from the field or from later imagery.

**Instructional flag example:** DF-01, `7300-00-3-R8`, `consistent_with_baseline`, proposed. Evidence: [UConn CLEAR](https://s.uconn.edu/wshedtool) 2016 baseline CCI 0.05, Mitigation, upland impervious 61.34%, riparian natural 58.81%; Save the Sound surface (0.5 m) turbidity at `STS-NWH-I-01` ranged from 1.45 to 4.93 NTU across 8 dates (2023-09-15 to 2024-10-11), with water temperature 13.20 to 26.96 deg C and dissolved oxygen 4.24 to 9.09 mg/L. The sample bundle carries an unsigned proposed nanopublication (`cw:reviewStatus "pending"`) illustrating the structure students and reviewers will sign once fieldwork starts.

## Workflow 3. Scenario to strategy

**Steps**
1. **Choose.** Pick the basin and a target: hold the category, or reach the next better category. CLEAR's Scenario Builder allows a target equal to or better than the current category.
2. **Set inputs.** Enter the four CLEAR change inputs in acres: impervious and Ag-like change in the upland, and in the riparian zone. Negative values mean a decrease.
3. **Compute.** Recompute WCI, BCI, CCI, EF and the category with the inferred formulas, or run CLEAR's Scenario Builder task.
4. **Record.** Store the run in `scenario_runs` and as a `cw:ScenarioRun` (`prov:Activity`) that `prov:used` the current assessment and generated a managed assessment.
5. **Interpret.** Read the result through ARIES roles: upland pressure (`cw:PressureSource`) and buffer filtration (`cw:BufferSink`).
6. **Brief.** Write a `strategy_briefs` row: basin, Recovery Category, CLEAR strategy text for that tier, recommended scenario, audience. Status starts as proposed.

**Mapping**

| CLEAR Scenario Builder item | SQLite column | Ontology statement |
|---|---|---|
| Impervious Change within Upland | `d_upland_impervious_ac` | `cw:uplandImperviousChangeAcre` |
| Ag-like Change within Upland | `d_upland_aglike_ac` | `cw:uplandAgLikeChangeAcre` |
| Impervious Change within Riparian | `d_riparian_impervious_ac` | `cw:riparianImperviousChangeAcre` |
| Ag-like Change within Riparian | `d_riparian_aglike_ac` | `cw:riparianAgLikeChangeAcre` |
| Managed CCI | `managed_cci` | `cw:managedCCI` on the managed `cw:BasinAssessment` |
| Managed Enrichment Factor | `managed_ef` | `cw:managedEF` |
| Managed Recovery Category | `managed_category` | `cw:recoveryCategory` |

**Validation checks**
- No land-cover class goes below zero acres after the change.
- Baseline recomputation matches stored CCI within 0.01 before scenarios are compared.
- Scenario assessments link back to the current assessment and never replace it.
- The brief's category matches the basin's stored `policy`.

**Worked briefs**

| Brief | Basin | Category | Recommended scenario | Result |
|---|---|---|---|---|
| SB-01 | 7300-00-3-R8 | Mitigation | SC-05 | CCI 0.047 to 0.192, EF 13.96 to 9.36, still Mitigation |
| SB-02 | 7300-02 | Recovery | SC-06 | CCI 0.47 to 0.573, EF 4.38 to 3.30, stays Recovery |
| SB-03 | 4000-44 | Conservation | none | Protect with land conservation and riparian protection |

## Workflow 4. Open data and reproducibility

**Steps**
1. **Build.** The joined export in this repository is `examples/creek-clear-classroom.db`, with `curriculum/sample-classroom-bundle.jsonld` and `curriculum/sample-classroom-bundle.trig`.
2. **Sanitize.** Keep roles only, keep the data-status label, and round station coordinates for public records (RFC 003).
3. **Check.** Parse the JSON-LD and TriG with rdflib; run the SQLite checks below.
4. **Receipt.** Record SHA-256 hashes of the source databases and the export in `sha256_receipts`.
5. **Package.** Pair the SQLite export with the TriG nanopublication bundle; the nanopublication cites the dataset record URI and blob CID (RFC 002).
6. **Publish (needs go-ahead).** Upload the SQLite file as a `town.dbshare.database` record on ATProto and list it on dbshare.town. Nothing in this package has been published.

**SQLite checks**

```sql
-- every station is joined to a known CLEAR basin
SELECT s.station_id FROM stations s LEFT JOIN clear_basins b USING (basin_uid) WHERE b.basin_uid IS NULL;
-- stored category agrees with CLEAR thresholds
SELECT basin_uid FROM clear_basins WHERE policy <> CASE WHEN wgt_cci >= 0.75 THEN 'Conservation'
  WHEN wgt_cci >= 0.43 THEN 'Recovery' ELSE 'Mitigation' END;
-- area rule holds
SELECT basin_uid FROM clear_basins WHERE ABS(a_ws - (a_wci + a_bci + a_wbd)) > 0.05;
-- rejected readings
SELECT source_reading_id FROM classroom_observations WHERE source_reading_id IN
  (SELECT source_reading_id FROM review_decisions WHERE status = 'rejected') GROUP BY source_reading_id;
```

**TriG layout**

| Graph | Contents |
|---|---|
| `cd:bundle/watershed-clear-sts-nwh-i-01` | Basin hierarchy, zones, CLEAR observations, station STS-NWH-I-01, 24 public Save the Sound observations, modeled scenarios, proposed flag, proposed brief |
| `cd:np/sts-nwh-i-01-baseline-check/assertion` | Instructional proposed baseline check (`reviewStatus: pending`), referencing 8 public WQP activities |
| `cd:np/sts-nwh-i-01-baseline-check/provenance` | Derivation from flag DF-01 and Save the Sound Water Quality Portal records |
| `cd:np/sts-nwh-i-01-baseline-check/pubinfo` | Publication info, unsigned instructional note, and CC0 license |

## SQLite schema

See `schemas/creek-clear-classroom.sql`. Tables: `clear_basins` (82 real CLEAR basins), `clear_towns` (6 towns), `stations`, `classroom_observations`, `review_decisions`, `discrepancy_flags`, `scenario_runs`, `strategy_briefs`, `ontology_map`, `sha256_receipts`.
