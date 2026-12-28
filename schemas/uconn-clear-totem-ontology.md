# UConn CLEAR Local Watershed Assessment Tool: Schema and Ontology Design

Machine-readable version in this repository: `uconn-clear-totem-ontology.ttl` (202 triples, GeoSPARQL, SOSA/SSN, PROV-O, nanopublications, ARIES source and sink roles).

## 1. Where the schema lives

The Local Watershed Assessment Tool (https://s.uconn.edu/wshedtool) is an ArcGIS Experience template. Its embedded apps point to public services on the UConn CLEAR ArcGIS Server:

| Service | URL | Role |
|---|---|---|
| Basin layer | https://clear-gis.uconn.edu/arcgis/rest/services/WatershedMetrics/CCI_basin_CT/MapServer/2 | "1m_100ft" polygons, one per local basin, 4,363 records |
| Town layer | https://clear-gis.uconn.edu/arcgis/rest/services/WatershedMetrics/basinCCI_byTown/MapServer/0 | Basin counts and acres by Recovery Category for each town |
| Scenario Builder task | https://clear-gis.uconn.edu/arcgis/rest/services/WatershedMetrics/LandCoverChangePntV4/GPServer/Land%20Use%20Decision%20Support%20v4 | "Land Use Decision Support v4": recomputes CCI, Recovery Category and EF for user land-cover changes |
| Land cover | https://clear-gis.uconn.edu/arcgis/rest/services/LandcoverCT/CCAP_Landcover2016_1m/MapServer | NOAA C-CAP 1 m land cover, 2016 |
| Riparian buffer | https://clear-gis.uconn.edu/arcgis/rest/services/WatershedMetrics/Riparian_Shoreline_100ftBuffer_cache/MapServer | 100-ft riparian and shoreline buffer |

The basin service also publishes 10 m and 30 m versions and 300-ft buffer versions (layers 3, 4, 6 to 8, 10 to 16). The apps use layer 2 (1 m, 100 ft, without waterbody).

## 2. Basin layer fields

The layer has 119 fields. Aliases equal field names; the web map popup supplies the reader-facing labels.

| Group | Fields | Meaning |
|---|---|---|
| Identity | `OBJECTID`, `basin_uid` | Local basin ID, for example `4000-40` or `7300-02` |
| Hierarchy | `major`, `mbas_no`; `regional`, `rbas_no`; `subregion`, `sbas_no`; `dbas_no`, `lbas_no`, `gazrecno` | Connecticut basin hierarchy numbers and names. Popup labels: Major, Region, Sub-Region |
| Area | `a_ws`, `a_wci`, `a_bci`, `a_wbd` | Basin acres, upland acres, riparian acres, waterbody acres (`a_ws = a_wci + a_bci + a_wbd`) |
| Upland classes | `a_wci_2` to `a_wci_23`, `p_wci_2` to `p_wci_23` | Acres and percent for each C-CAP class code in the upland |
| Upland 3 classes | `a_wci_nat`, `p_wci_nat`, `a_wci_ic`, `p_wci_ic`, `a_wci_ag`, `p_wci_ag` | Natural, Impervious, Ag-like in the upland watershed |
| Riparian classes | `a_bci_2` to `a_bci_23`, `p_bci_*` | C-CAP class acres and percent in the 100-ft riparian zone |
| Riparian 3 classes | `a_bci_nat`, `p_bci_nat`, `a_bci_ic`, `p_bci_ic`, `a_bci_ag`, `p_bci_ag` | Natural, Impervious, Ag-like in the riparian zone |
| Indices | `wci`, `bci`, `wgt_cci` | Watershed Condition Index, Buffer Condition Index, weighted Combined Condition Index |
| Category | `policy` | Recovery Category: Conservation, Recovery, Mitigation |
| Nitrogen | `ef`, `tn_lbs`, `tn_tons` | Enrichment Factor; `tn_lbs` equals `ef` in all 4,363 records; `tn_tons` is a load estimate |
| Waterbody variants | `wci_wbd`, `wgt_cci_wbd`, `policy_wbd`, `ef_wbd`, `tn_lbs_wbd`, `tn_tons_wbd` | Versions computed with waterbody included |

No field has a coded-value domain. The popup uses six Arcade expressions: three show the Recovery Category from `policy`, and three color the CCI (green when `wgt_cci >= 0.75`, yellow when `0.43 <= wgt_cci < 0.75`, red when `wgt_cci < 0.43`).

Town layer fields: `town`, `county`, `a_town`, `cnt_basin`, `p_basin`, and `a_`, `p_`, `cnt_` for Conservation, Mitigation and Recovery.

Scenario Builder task inputs: a point location, a Target Recovery Category (Conservation, Recovery or Mitigation; only equal or better than the current category is allowed), and four changes: Impervious Change within Upland, Ag-like Change within Upland, Impervious Change within Riparian, Ag-like Change within Riparian (positive for increase, negative for decrease). Output "CCI Comparison Table": Basin ID, Sub Region, Regional, Major, Acre, Current, Managed and Target Recovery Category, Current CCI, Managed CCI, Deviation from Target CCI, Current and Managed Enrichment Factor.

## 3. Formulas and thresholds

Verified from the CLEAR webinar (Lei-Parent and Arnold, Fall 2022) and the popup Arcade:

- Land-cover weights: Natural 1, Ag-like 2, Impervious 7.
- Recovery Category: Conservation if CCI >= 0.75; Recovery if 0.43 <= CCI < 0.75; Mitigation if CCI < 0.43. All 4,363 stored `policy` values match these thresholds.
- CCI ranges from 0 (poor) to 1 (excellent) and was fitted to CT DEEP MMI (160 samples from 144 sites). The webinar scatter plot reads MMI = 0.6131 x weighted CCI + 0.1972, R squared = 0.4981.
- EF is the ratio of expected nitrogen load to a theoretical natural load, where 1 means the natural condition.

Verified by recomputation from the 4,363 published records (inferred formulas, since CLEAR does not publish the equations):

- WCI = N / (N + 2 AL + 7 IC), using upland acres. Maximum difference from stored `wci`: 0.005, which is the two-decimal rounding.
- BCI = N / (N + 2 AL + 7 IC), using riparian acres. Maximum difference from stored `bci`: 0.005.
- CCI combination, piecewise on unrounded WCI and BCI:
  - if BCI >= WCI: CCI = WCI x (1 - WCI + BCI)
  - if BCI < WCI: CCI = WCI - (WCI - BCI) x (1 - WCI) x BCI
  - Within 0.01 of stored `wgt_cci` for 97.4% of basins, RMSE 0.008, and the Recovery Category agrees for 98.8%. This is an approximation of CLEAR's unpublished combination.
- EF = exp(2.7642 - 2.7411 x CCI). Maximum difference from stored `ef`: 0.010. Also inferred.

## 4. Ontology mapping

| CLEAR field or concept | Standard term | Notes |
|---|---|---|
| Basin polygon | `geo:Feature`, `geo:Geometry` | GeoSPARQL |
| `major` > `regional` > `subregion` > `basin_uid` | `geo:sfWithin` chain | Local basin within sub-region within region within major basin |
| Upland watershed (`a_wci`) | `geo:sfWithin` local basin; ARIES pressure source | Everything in the basin outside the buffer |
| 100-ft riparian zone (`a_bci`) | `geo:sfWithin` local basin; ARIES buffer sink | Most common CT inland wetland upland review width |
| Town | `geo:Feature`; basins overlap towns | Town layer summarizes basins by Recovery Category |
| Natural, Impervious, Ag-like acres and percent | `sosa:Observation` on the zone (`sosa:FeatureOfInterest`), `sosa:observedProperty` share | Derived from 1 m NOAA C-CAP 2016 |
| `wci`, `bci`, `wgt_cci`, `ef` | `sosa:Observation` with index as `sosa:observedProperty` | Model-derived observations |
| Classroom readings: water clarity, temperature, dissolved oxygen, canopy cover | `sosa:Observation`, `sosa:madeBySensor` Perceptagon sensor | Bottom-up ground truth at stations inside a local basin |
| CT DEEP MMI samples | `sosa:Observation`, property MMI | Calibration target for CCI |
| Basin assessment | `prov:Entity`, `prov:wasDerivedFrom` index observations, `prov:wasAttributedTo` UConn CLEAR | Append-only record |
| Scenario Builder run | `prov:Activity`, `prov:used` current assessment, generates managed assessment | Counterfactual, kept separate from current state |
| Reviewer confirmation | Nanopublication (`np:hasAssertion`, `np:hasProvenance`, `np:hasPublicationInfo`) signed in the Totem DKR | Proposed claims stay separate from confirmed claims |
| `policy` | Recovery Category individual: Conservation, Recovery, Mitigation | Drives the action strategies |

Roles: Perceptagon is the sensor hardware that produces classroom observations. Totem is the provenance and knowledge layer that records statements and confirmations inside a user's Dynamic Knowledge Repository (DKR).

## 5. ARIES bridge

CLEAR frames the upland as "pressures from watershed land use" and the riparian buffer as "mitigative effects of buffer". In ARIES / k.LAB terms (Villa et al. 2014; Villa et al. 2009; Capriolo et al. 2020), the upland watershed takes the source role of a pressure, and the 100-ft riparian zone takes the sink role of a buffering ecosystem service. The inferred CCI combination follows that reading: when the buffer scores at least as well as the upland (BCI >= WCI, true for 3,844 of 4,363 basins), CCI rises above WCI in proportion to the buffer advantage; when the buffer is worse, CCI falls below WCI by a smaller amount. Nitrogen EF expresses the resulting load as proportional dosing relative to a natural baseline.
