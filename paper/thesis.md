# Cybernetic AI through Dual-Ended Graph Governance: Verified Provenance, Stratified Execution, and Closed-Loop Deployment in Totem, DKR, Perceptagon, and ShurIQ

Version 2, December 24, 2026. Document CAI-PAPER-02.

Author: Jonny Dubowsky

## Abstract

Large language models generate fluent text across open domains, yet unconstrained probabilistic generation fails when scientists, educators, and analysts require auditable memory, procedural validity, and accountable human oversight. Three preprints released on 21 November 2025 establish the basis for dual-ended graph governance: MirrorMind stores individual cognitive history in an explicit persona graph [13], PersonaAgent with GraphRAG models collective structure in community-aware knowledge graphs [5], and EarthAgent constrains execution with a stratified task-dependency graph through a Hierarchical Task Abstraction Mechanism (HTAM) [4]. In each system the language model acts as a semantic transformation operator bounded by graph-structured inputs and topologically constrained outputs.

This synthesis organizes an operational cybernetic AI stack across four integrated layers. Perceptagon provides the physical sensing and actuation hardware framework grounded in second-order cybernetics. Totem provides the software provenance layer that records signed claims, human confirmations, and capability-attenuated authority inside each user's Dynamic Knowledge Repository (DKR). Creek provides the open watershed curriculum and public dataset for classroom watershed monitoring. ShurIQ provides the commercial demonstration in market intelligence. Automated test suites (45 passing workspace tests in `totem-rs`; 84 integration runs with 458 assertions in FAIRStation) verify that signed provenance, schema checks, and human review operate together as a repeatable loop. A geospatial layer adds basin condition context from ARIES / k.LAB semantic modeling and the UConn CLEAR Local Watershed Assessment Tool, which scores 4,363 Connecticut local basins. The worked example reports published CLEAR records for the basins that contain 18 access points of the Norwalk River Valley Trail: 12 access points lie in Mitigation basins and 6 in Recovery basins. Student station readings enter the dataset through the accompanying course and workshops.

**Keywords:** cybernetic AI; dual-ended graph governance; knowledge graphs; append-only signed provenance; nanopublications; hierarchical task abstraction; second-order cybernetics; truth-maintained epistemic state; geospatial intelligence; watershed condition assessment

## 1. Introduction

Autonomous language-model agents frequently fail in scientific fieldwork, classroom inquiry, and commercial intelligence because open-ended next-token generation lacks durable memory, verifiable provenance, and hard procedural constraints. An unconstrained agent that selects tools in a free-form loop can run analysis on uncalibrated data, fabricate citations, or mutate shared state without an audit trail. Retraining model weights to correct a factual or procedural error is slow, opaque, and expensive.

Cybernetic AI addresses this failure mode by embedding probabilistic generative models inside deterministic control architectures. External graphs store validated individual and collective context. External task topologies constrain the permissible execution paths. The language model translates structured graph state into fluent reasoning and candidate actions. When an agent makes a reasoning error, an operator repairs a node, an edge, or a dependency rule in the graph, and the model weights stay unchanged.

**Core thesis.** Reliable cybernetic AI requires closing the loop between physical or institutional sensing, externalized individual and collective knowledge graphs, topologically stratified execution, cryptographic provenance, and explicit human epistemic gating.

The paper makes four contributions.

1.  It states dual-ended graph governance as a design pattern that joins state-space expansion on the input side with action-space constriction on the output side (Section 2).
2.  It describes a five-stage closed-loop architecture and maps each component to established capabilities and standards (Section 3).
3.  It adds a geospatial layer built on ARIES / k.LAB and UConn CLEAR, recovers the unpublished CLEAR index equations by recomputation, and reports published basin records for every access point of the Norwalk River Valley Trail (Section 4).
4.  It reports the implementation evidence that currently supports the architecture, together with its limits and an open research agenda (Sections 5 to 7).

## 2. Background: dual-ended graph governance

Three research groups released concurrent preprints on 21 November 2025. Read together, they place explicit graphs on both ends of a language model.

**Individual state-space expansion.** MirrorMind models a scientist's research trajectory, publication lineage, and evolving vocabulary as an explicit persona graph outside the neural network [13]. Retrieval traverses structured edges before the language model generates text.

**Collective state-space expansion.** PersonaAgent with GraphRAG constructs community-aware knowledge graphs that combine an individual's historical behavior with summarized global interaction patterns through graph-grounded retrieval-augmented generation [5].

**Procedural action-space constriction.** EarthAgent replaces unstructured agent loops and social role-playing with HTAM [4]. HTAM partitions a domain's task-dependency graph $G = (V, E)$ into disjoint ordered layers such that every dependency points from an equal or lower layer to an equal or higher layer:

$$V = \bigcup_{l=1}^{L} V_l, \qquad (u, v) \in E,\; u \in V_i,\; v \in V_j \;\Rightarrow\; i \le j. \tag{1}$$

A top-down planning pass selects the active sub-agents of each layer from layer $L$ to layer 1, conditioned on the query $Q$ and on the selections already made above:

$$S_l = \pi_l\left(Q,\, S_{l+1}, \dots, S_L\right). \tag{2}$$

A bottom-up execution pass then composes typed outputs from layer 1 to layer $L$:

$$O_l = f_{S_l}\left(O_{l-1}\right). \tag{3}$$

Because every layer 2 function requires a layer 1 output object, the agent cannot skip prerequisite calibration or preprocessing. Figure 1 shows the stratification applied to a watershed workflow.

![htam](figures/figure-1-htam.svg)

**Figure 1.** Stratified task hierarchy for a watershed workflow under HTAM. Planning selects sub-agents from the top layer down (Eq. 2). Execution composes typed outputs from the bottom layer up (Eq. 3). An upper layer cannot run until the layer below has produced its typed output.

Across the three systems the language model operates as a bounded semantic transformation function. The term dual-ended graph governance names this arrangement: graphs expand the validated state available to the model on the input side, and graphs constrict the actions available to the model on the output side.

## 3. Closed-loop architecture

The framework organizes intelligence into five sequential stages (Figure 2). The stages couple state-space expansion on the input side with action-space constriction and cryptographic accountability on the output side. Table 1 maps each stack component to established capabilities and reference standards.

![architecture](figures/figure-2-closed-loop.svg)

**Figure 2.** Five-stage closed loop. Stages 1 and 2 expand the validated state available to the model. Stage 3 bounds the model with schema checks and a stratified task hierarchy. Stages 4 and 5 gate, sign, and release confirmed records. Confirmed records and rule edits feed back into sensing and memory.

### 3.1. Stage 1: sensing and second-order hardware loops

Perceptagon is the physical hardware framework for environmental and participatory sensing. Grounded in second-order cybernetics [7], a Perceptagon installation structures three nested feedback loops. In the first-order loop, sensors measure environmental variables such as water clarity, dissolved oxygen, and water temperature, and declarative rules map observations to sound, light, or field logs. In the second-order loop, designers or educators inspect first-order behavior and modify compositional or sampling rules, and each rule edit is stored as an authored, timestamped record. In the third-order loop, civic institutions, watershed stewards, and scientists evaluate recorded outcomes against shared goals and adjust target criteria. Perceptagon records raw observations with explicit data-status tags (observed, synthetic, missing, stale, predicted) using W3C SOSA/SSN conventions [12].

In the watershed-monitoring loop, students measure water clarity, temperature, dissolved oxygen, and canopy cover at local stream stations with Perceptagon sensors and confirm the records in Totem. Creek is the open watershed curriculum and public dataset for that program. The geospatial layer (Section 4) places top-down basin context around these bottom-up station observations, so each station sits inside a basin whose land cover and condition are known before any local reading is interpreted.

### 3.2. Stage 2: externalized individual and collective memory

Observations, field notes, and literature enter the user's Dynamic Knowledge Repository. The DKR holds the user's Totem Persona data alongside personal and shared knowledge graphs. Following MirrorMind and PersonaAgent, the DKR separates personal trajectory edges (what an individual student, scientist, or analyst has recorded, reviewed, and confirmed) from collective domain graphs (shared watershed ontologies, scientific citations, and community discourse graphs). Both memory streams remain inspectable and editable outside model weights.

### 3.3. Stage 3: schema-checked transformation and stratified execution

When a user poses a question or submits a raw artifact (a handwritten field sheet, a photograph, an audio recording, or a market source), a language model performs bounded semantic transformation. In classroom workflows, schema-checked intake proposes a structured JSON candidate that contains a proposed ontology class, numerical readings, units, a confidence score, and a source citation. In multi-step scientific workflows, an HTAM hierarchy enforces prerequisite ordering: data acquisition and unit calibration complete before spatial or ecological processing, and processing completes before synthesis.

### 3.4. Stage 4: human epistemic gating and signed provenance

No probabilistic candidate enters confirmed memory automatically. A human reviewer inspects the proposed record, checks units and source evidence against domain rules, and records an explicit approval, revision, or rejection. Totem writes the confirmed statement into the DKR as a W3C RDF 1.1 TriG dataset [11] organized into four named graphs: Head, assertion, provenance, and publication info. The compiled Rust `totem` binary computes a deterministic content hash (Trusty URI) and a cryptographic signature over the four graphs, following the nanopublication model [2].

Totem separates three concerns. Meaning is what the claim asserts. Belief is who reviewed and confirmed the claim, with truth-maintained status. Authority is the set of capability-attenuated permissions that define who may approve or publish. This separation prevents silent state corruption. Basin assessments from UConn CLEAR, Scenario Builder runs, and classroom station readings are stored as separate proposed and confirmed claims, so a modeled basin score, a hypothetical land-cover scenario, and a student measurement each keep their own review history.

### 3.5. Stage 5: federated open traces and commercial demonstration

Confirmed records move into public or institutional distribution. For open science and education, `totem-atproto` bridges nanopublications with AT Protocol records under RFC 3986 validation, which yields portable, verifiable research traces across decentralized networks. For commercial decision-making, ShurIQ applies the same governance pattern to brand and market intelligence. Automated workflows extract typed signals nightly, discourse network analysis measures structural gaps and topical modularity, a rubric registry combines observable inputs with graph-structural metrics, and a daily human ruling panel approves state deltas before confirmed publication.

**Table 1.** Capability matrix. Each stack component is described in established research vocabulary and tied to reference standards and primitives.

| Component             | Role in the loop                                                            | Established capabilities                                                                                                                                                                                | Standards and primitives                                                                                                                    |
|-----------------------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Perceptagon           | Physical hardware framework for sensing and participatory actuation         | Second-order cybernetic feedback control with nested participant, designer, and civic loops; standardized sensor observation capture; physical-digital instrumentation                                  | W3C SOSA/SSN JSON-LD observations; Conversation Theory [7]                                                                                |
| DKR                   | User-owned external memory for Totem Persona data and knowledge graphs      | Individual cognitive trajectory modeling; community-aware graph-grounded retrieval-augmented generation; bitemporal knowledge storage                                                                   | W3C RDF 1.1 TriG named graphs; small-world associative networks                                                                             |
| Totem                 | Software provenance and governance layer inside the DKR                     | Append-only signed provenance; content-addressed integrity; truth-maintained epistemic state; capability-attenuated authority; formally specified authorization; metered sandboxed execution            | RDF 1.1 TriG; nanopublications and Trusty URIs [2]; RSA signatures; RFC 3986; Eclipse Biscuit; Cedar Policy; RFC 8785 JCS; Wasmi / Rhai   |
| Creek and FAIRStation | Human-reviewed educational deployment from field sheet to signed claim      | Schema-checked structured extraction; human-in-the-loop epistemic gating; hierarchical task-dependency stratification; decentralized federated publishing                                               | JSON Schema validation; `totem` CLI; AT Protocol DID and AT-URI bridge; IPFS content identifiers                                            |
| Geospatial layer      | Top-down land-cover and basin-condition context around station observations | Spatial containment hierarchy; semantic observation of land-cover shares and condition indices; ecosystem-service source, sink, and flow modeling; append-only provenance for assessments and scenarios | OGC GeoSPARQL [6]; W3C SOSA/SSN [12]; W3C PROV-O [10]; ARIES / k.LAB [8, 9]                                                         |
| ShurIQ                | Commercial market-intelligence demonstration                                | Automated open-source signal extraction; discourse network analysis and structural-gap detection; rubric-based longitudinal state scoring; scheduled human ruling-panel verification                    | Text network analysis (betweenness centrality, modularity, community detection); typed insight objects; confirmed-state publication ledgers |

## 4. Geospatial layer: ARIES semantic modeling and UConn CLEAR basin assessment

The geospatial layer extends the closed loop from station readings to the basins that contain the stations. Two bodies of academic and applied work ground this extension.

### 4.1. ARIES / k.LAB

ARIES (Artificial Intelligence for Ecosystem Services) and its k.LAB modeling language express a query as "observe concept in context". An observation concept carries its units and its place and time context, and the modeling system assembles a suitable model for that context [1, 8, 9]. ARIES assigns source, sink, and flow roles to ecosystem services and checks scale alignment across coordinate reference system, resolution, season, and units before layers are combined. The companion software in the repository implements a semantic GIS layer registry, bitemporal canopy change detection with cloud and shadow gating, a riparian sediment retention and turbidity attenuation model slot, and a TriG provenance bundle with five named graphs.

### 4.2. UConn CLEAR Local Watershed Assessment Tool

CLEAR scores Connecticut local watersheds from 1 m NOAA C-CAP land cover (2016 imagery), simplified to Natural, Impervious, and Ag-like classes [3]. The live basin layer contains 4,363 Connecticut local basins that average about 786 acres (the 2022 webinar reports 4,362). Each local basin is divided into an upland watershed, which carries the pressures from watershed land use, and a 100-foot riparian buffer, which carries the mitigative effects of the buffer. The Watershed Condition Index (WCI) scores the upland, the Buffer Condition Index (BCI) scores the buffer, and the two combine into the Combined Condition Index (CCI), scaled from 0 (poor) to 1 (excellent). CLEAR fitted CCI to the CT DEEP Macroinvertebrate Multi-metric Index (MMI) using 160 samples from 144 sites. The webinar scatter plot reads MMI = 0.6131 × weighted CCI + 0.1972, with $R^2 = 0.4981$. The Nitrogen Enrichment Factor (EF) is the ratio of expected nitrogen load to a theoretical natural load, where 1 denotes the natural condition.

CLEAR assigns each basin a Recovery Category from its CCI and pairs each category with a management strategy (Table 2). The tool has four stages: Story Map, CCI Dashboard, Scenario Builder, and Strategies. Scenario Builder takes a point location, a target Recovery Category, and impervious and ag-like change in the upland and riparian zones, and returns current, managed, and target category, current and managed CCI, deviation from target CCI, and current and managed EF.

**Table 2.** CLEAR Recovery Categories, thresholds, and strategies, with basin counts for the 79 local basins of the Norwalk region (Norwalk River, Silvermine River, and Comstock Brook).

| Recovery Category | CCI range          | Strategy                                       | Norwalk region basins |
|-------------------|--------------------|------------------------------------------------|-----------------------|
| Conservation      | CCI ≥ 0.75         | Land conservation and riparian protection      | 1                     |
| Recovery          | 0.43 ≤ CCI \< 0.75 | Reforesting key areas and riparian restoration | 37                    |
| Mitigation        | CCI \< 0.43        | Riparian restoration and urban tree canopy     | 41                    |

### 4.3. Recovered index equations

CLEAR does not publish the index equations. The following forms were inferred from the public schema and verified by recomputation against all 4,363 published basin records. With $N$, $A$, and $I$ the Natural, Ag-like, and Impervious acres of a zone, and land-cover weights of 1, 2, and 7, the zone index is

$$\mathrm{WCI},\ \mathrm{BCI} \;=\; \frac{N}{N + 2A + 7I}, \tag{4}$$

evaluated on upland acres for WCI and on riparian acres for BCI. Both forms match the stored values within 0.005. The combined index follows a piecewise rule:

$$\mathrm{CCI} = \begin{cases} \mathrm{WCI}\,(1 - \mathrm{WCI} + \mathrm{BCI}), & \mathrm{BCI} \ge \mathrm{WCI},\[3pt] \mathrm{WCI} - (\mathrm{WCI} - \mathrm{BCI})(1 - \mathrm{WCI})\,\mathrm{BCI}, & \mathrm{BCI} < \mathrm{WCI}. \end{cases} \tag{5}$$

The recomputed CCI falls within 0.01 of the stored CCI for 97.4% of basins and yields the same Recovery Category for 98.8% of basins. The enrichment factor is approximated by

$$\mathrm{EF} \approx \exp\left(2.7642 - 2.7411\,\mathrm{CCI}\right), \tag{6}$$

within 0.010 of the stored EF. The stored `policy` value matches the published Recovery Category thresholds for all 4,363 basins. Figure 3 shows the same check on the 82 basins distributed with the repository.

![basins](figures/figure-3-basin-condition.svg)

**Figure 3.** Published UConn CLEAR records for the basins in the repository example database. (a) Upland and riparian condition for the 79 Norwalk region basins; most basins sit above the dashed line of equal scores, so the riparian buffer scores higher than the upland. (b) CCI recomputed with Eqs. 4 and 5 from published land-cover acres against the published CCI for all 82 basins (79 Norwalk region, 3 Connecticut Main Stem).

### 4.4. Worked example: the Norwalk River Valley Trail

The Norwalk River Valley Trail (NRVT) runs north from Long Island Sound at Norwalk through Wilton, Ridgefield, and Redding to Danbury. The NRVT Watershed Atlas assigns each of 18 trail access points to the CLEAR local basin that contains it. Table 3 and Figure 4 report the published CLEAR record for each access point. All values are public CLEAR records retrieved on 2026-12-24. The 18 access points fall in 14 distinct local basins: 12 access points lie in Mitigation basins and 6 lie in Recovery basins. Condition is lowest at the urban southern end, where the three access points in basin 7300-00-3-R8 share a CCI of 0.05 and an EF of 13.83, and rises through Wilton toward the Saugatuck headwaters at the Ridgefield and Redding border (CCI 0.71).

**Table 3.** Published UConn CLEAR basin record at each NRVT access point. WCI, BCI, and EF are listed for basins inside the 79-basin Norwalk region dataset distributed with the repository; five access points lie in adjacent regional basins, for which the atlas reports CCI and category.

| No. | Access point                 | Town       | Local basin   | Subregion           | WCI  | BCI  | CCI  | EF    | Category   |
|-----|------------------------------|------------|---------------|---------------------|------|------|------|-------|------------|
| 01  | Calf Pasture Beach           | Norwalk    | 7000-23       | Southwest Shoreline |      |      | 0.10 |       | Mitigation |
| 02  | Maritime Aquarium            | Norwalk    | 7300-00-3-R8  | Norwalk River       | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 03  | Mathews Park                 | Norwalk    | 7300-00-3-R8  | Norwalk River       | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 04  | Union Park                   | Norwalk    | 7300-00-3-R8  | Norwalk River       | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 05  | Deering Pond at Broad Street | Norwalk    | 7300-00-3-L10 | Norwalk River       | 0.15 | 0.54 | 0.21 | 8.92  | Mitigation |
| 06  | Grist Mill Road              | Norwalk    | 7300-00-3-R5  | Norwalk River       | 0.17 | 0.16 | 0.17 | 9.95  | Mitigation |
| 07  | Wilton Loop south end        | Wilton     | 7300-13       | Norwalk River       | 0.41 | 0.73 | 0.54 | 3.61  | Recovery   |
| 08  | Sharp Hill Road              | Wilton     | 7300-13       | Norwalk River       | 0.41 | 0.73 | 0.54 | 3.61  | Recovery   |
| 09  | Merwin Meadows Park          | Wilton     | 7301-00       | Comstock Brook      | 0.36 | 0.70 | 0.48 | 4.26  | Recovery   |
| 10  | Twin Oaks Lane               | Wilton     | 7300-12       | Norwalk River       | 0.35 | 0.56 | 0.42 | 5.02  | Mitigation |
| 11  | Skunk Lane                   | Wilton     | 7300-12       | Norwalk River       | 0.35 | 0.56 | 0.42 | 5.02  | Mitigation |
| 12  | Cannondale station           | Wilton     | 7300-00-2-R8  | Norwalk River       | 0.32 | 0.39 | 0.34 | 6.25  | Mitigation |
| 13  | Allens Meadows Park          | Wilton     | 7300-11       | Norwalk River       | 0.32 | 0.55 | 0.39 | 5.45  | Mitigation |
| 14  | Simpaug Turnpike             | Ridgefield | 7300-00-2-L3  | Norwalk River       | 0.45 | 0.58 | 0.51 | 3.92  | Recovery   |
| 15  | Fire Hill Road               | Ridgefield | 7200-03       | Saugatuck River     |      |      | 0.71 |       | Recovery   |
| 16  | Picketts Ridge Road          | Redding    | 7200-04       | Saugatuck River     |      |      | 0.57 |       | Recovery   |
| 17  | Tarrywile Park               | Danbury    | 6600-04       | Still River         |      |      | 0.24 |       | Mitigation |
| 18  | Rogers Park                  | Danbury    | 6604-02       | Sympaug Brook       |      |      | 0.30 |       | Mitigation |

![nrvt_profile](figures/figure-4-nrvt-cci-profile.svg)

**Figure 4.** Combined Condition Index of the CLEAR local basin at each of 18 NRVT access points, ordered south to north. Dashed lines mark the Recovery Category thresholds at 0.43 and 0.75. Source: UConn CLEAR basin layer, retrieved 2026-12-24.

The trail gives the course a fixed transect. Each access point is a candidate station where a class can log water clarity, temperature, dissolved oxygen, and canopy cover with Perceptagon sensors. The published basin score supplies the prior against which a confirmed reading is interpreted, and the Totem DKR stores the basin assessment and the station reading as separate claims. Student station readings enter the public dataset through the accompanying course and workshops; this paper reports none.

### 4.5. Ontology bridge

The companion maps the CLEAR schema onto established standards (Table 4). The public ArcGIS services retrieved on 2026-12-24 comprise the basin layer (119 fields, including `basin_uid`, `major`, `regional`, `subregion`, upland and riparian acres, `wci`, `bci`, `wgt_cci`, `policy`, and `ef`), the town layer, and the Scenario Builder geoprocessing task.

**Table 4.** Mapping from the CLEAR schema to reference vocabularies.

| Vocabulary                               | Mapping                                                                                                                                                                                                                                      |
|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GeoSPARQL [6]                          | `major`, `regional`, `subregion`, and `basin_uid` form a `geo:sfWithin` chain; the upland watershed and the 100-foot riparian zone are zones within the local basin.                                                                         |
| SOSA/SSN [12]                          | Land-cover shares, WCI, BCI, CCI, and EF are `sosa:Observation` records on zones or basins; classroom readings come from Perceptagon sensors; CT DEEP MMI samples are the calibration observations.                                          |
| PROV-O [10] and nanopublications [2] | Basin assessments are `prov:Entity` records attributed to UConn CLEAR; Scenario Builder runs are `prov:Activity` records kept separate from current state; reviewer confirmations are signed assertions recorded by Totem in the user's DKR. |
| ARIES [8, 9]                           | The upland watershed takes the pressure source role, the riparian buffer takes the buffer sink role, and CCI and EF summarize the ecosystem-service flow.                                                                                    |

## 5. Implementation evidence

Current software builds verify the core primitives and the end-to-end workflow. Table 5 summarizes the automated test results.

**Table 5.** Automated verification of the provenance kernel and the classroom workflow. All workspace tests, formatting checks, and lints pass.

| Suite              | What the tests verify                                                                  | Tests | Result         |
|--------------------|----------------------------------------------------------------------------------------|-------|----------------|
| totem-trig         | W3C RDF 1.1 TriG parsing, serialization, and sorted N-Quads round trips                | 15    | pass           |
| totem-nanopub      | Trusty URI generation, RSA signing, verification, and rejection of a one-byte tamper   | 6     | pass           |
| totem-atproto      | Bidirectional AT-URI and nanopublication bridging under RFC 3986 constraints           | 19    | pass           |
| totem-cli          | JSON stdin and stdout execution of the compiled binary                                 | 5     | pass           |
| totem-rs workspace | Standalone 1.19 MB `totem` binary across four crates                                   | 45    | 45 pass        |
| FAIRStation        | Integration runs with the Rust signer invoked directly and no fallback; 458 assertions | 84    | 0 fail, 1 skip |

**Signer parity and tamper resistance.** Signing the watershed cohort test fixture transforms 26 unsigned quads (Head 4, assertion 9, provenance 9, publication info 4) into 30 signed quads by appending 4 signature quads with 0 dropped triples. The Rust and Python signers produce identical Trusty URIs under shared keys, and both reject single-byte tampering. On the stormwater ATProto bridge fixtures, projection and signing expand 30 quads to 38 and 42 signed quads with verified Trusty URI parity.

**Curriculum grounding.** The Creek lesson plan documents the workflow from field sheet to signed claim and includes an HTAM lesson that shows students how layered dependency locks prevent uncalibrated water-quality analysis.

**Commercial operation.** ShurIQ production workflows operate over five-dimension vertical rubrics that combine observable market inputs with discourse-graph structural metrics, and pair nightly automated signal extraction with morning human ruling-panel approval before confirmed state updates.

**Geospatial verification.** The live CLEAR basin layer exposes 4,363 Connecticut local basins with WCI, BCI, CCI, Recovery Category, and EF, and all stored Recovery Categories match the published thresholds. The GIS inspector shows 82 verified basins, a browser scenario builder, the CLEAR strategies, and the schema and ontology map.

## 6. Limitations and data status

1.  **Station readings.** This version reports published CLEAR basin records only. Student station readings arrive with the course and workshops. The repository also distributes practice files that carry synthetic readings, labeled as synthetic; those files are teaching material and are excluded from the evidence in this paper.
2.  **Inferred equations.** Equations 4 to 6 are recovered by recomputation and are unconfirmed by CLEAR. The combined index departs from the stored value by more than 0.01 for 2.6% of basins statewide.
3.  **Calibration strength.** The CLEAR fit of CCI to MMI has $R^2 = 0.4981$, and the land cover dates from 2016 imagery. A basin score is a prior for a station and does not substitute for a measurement.
4.  **Scope of verification.** The evidence in Section 5 consists of software tests. The effect of provenance inspection on reviewer accuracy and student reasoning has not been measured.
5.  **Preview status.** The GIS inspector and the companion write-up are preview deployments.

## 7. Open research agenda

1.  **Formal verification of epistemic transitions.** Integrate Eclipse Biscuit capability attenuation and Cedar authorization policies into the `totem-rs` write path so that every belief-state transition carries a machine-checkable authority proof.
2.  **Structural evaluation of agent plans.** Apply the Weighted Structural Edit Distance of GeoPlan-bench [4] to classroom watershed workflows and to commercial research pipelines.
3.  **Longitudinal human-review calibration.** Measure how explicit provenance inspection and second-order rule histories affect reviewer accuracy, student scientific reasoning, and analyst trust over repeated cycles.
4.  **Geospatial ground-truth calibration.** Test whether signed classroom observations of water clarity, dissolved oxygen, temperature, and canopy cover at NRVT access points update the CCI-based Recovery Category of the basins that contain the stations, and whether ARIES source, sink, and flow models reproduce WCI, BCI, and CCI on the same 1 m land cover.

## Data and code availability

| Resource                    | Location                                                             |
|-----------------------------|----------------------------------------------------------------------|
| Source, schemas, curriculum | github.com/jonnydubowsky/creek-stream-science (main)                 |
| Web reading edition         | cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev                |
| NRVT Watershed Atlas        | nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev               |
| NRVT SQLite dataset         | dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail   |
| GIS Inspector               | aries-gis-demo-v1.shuriq-concept-space.pages.dev                     |
| CLEAR assessment tool       | s.uconn.edu/wshedtool                                                |
| Discussion                  | github.com/jonnydubowsky/creek-stream-science/discussions            |
| Research poster (PDF)       | cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/cybernetic-ai-research-poster.pdf |
| Interactive research poster | cybernetic-ai-poster.apps.grok.bot                                   |

## Acknowledgments

Contributions by David Muller of Sense Collective.

Discover AI (https://www.youtube.com/@code4ai) is a source that helped synthesize these ideas together. Part 1, "AI Dual Manifold Cognitive Architecture (Experts only)" (https://www.youtube.com/watch?v=8GGuKOrooJA, 27 November 2025), covers MirrorMind (arXiv:2511.16997) and PersonaAgent with GraphRAG (arXiv:2511.17467). The channel's members-only Part 2 covers EarthAgent / HTAM (arXiv:2511.17198) and the Cybernetic AI synthesis.

## References

1.  Capriolo, A., Boschetto, R. G., Mascolo, R. A., Balbi, S., and Villa, F. (2020). Biophysical and economic assessment of four ecosystem services for natural capital accounting in Italy. *Ecosystem Services*, 46, 101207.
2.  Kuhn, T., Chichester, C., Krauthammer, M., Queralt-Rosinach, N., Verborgh, R., Giannakopoulos, G., Ngonga Ngomo, A.-C., Viglianti, R., and Dumontier, M. (2016). Decentralized provenance-aware publishing with nanopublications. *PeerJ Computer Science*, 2, e78.
3.  Lei-Parent, Q., and Arnold, C. (2022). An online tool to assess the health of local watersheds. UConn CLEAR Webinar Series.
4.  Li, K., Wang, J., Wang, Z., Qiao, H., Zhang, W., Meng, D., and Cao, X. (2025). Designing domain-specific agents via hierarchical task abstraction mechanism. arXiv:2511.17198.
5.  Liang, S., Zhang, Y., and Guo, Y. (2025). PersonaAgent with GraphRAG: Community-aware knowledge graphs for personalized LLM. arXiv:2511.17467.
6.  Open Geospatial Consortium. (2012). *OGC GeoSPARQL: A Geographic Query Language for RDF Data*.
7.  Pask, G. (1975). *Conversation, Cognition and Learning: A Cybernetic Theory and Methodology*. Elsevier.
8.  Villa, F., Ceroni, M., Bagstad, K., Johnson, G., and Krivov, S. (2009). ARIES (Artificial Intelligence for Ecosystem Services): A new tool for ecosystem services assessment, planning, and valuation. BioEcon conference paper.
9.  Villa, F., Bagstad, K. J., Voigt, B., Johnson, G. W., Portela, R., Honzák, M., and Batker, D. (2014). A methodology for adaptable and robust ecosystem services assessment. *PLOS ONE*, 9(3), e91001.
10. World Wide Web Consortium. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.
11. World Wide Web Consortium. (2014). *RDF 1.1 TriG: RDF Dataset Language*. W3C Recommendation.
12. World Wide Web Consortium. (2017). *Semantic Sensor Network Ontology*. W3C Recommendation.
13. Zeng, Q., Fan, B., Chen, Z., Ren, S., Zhou, Z., Zhang, X., Zhen, Y., Xu, F., Li, Y., and Liu, T.-Y. (2025). MirrorMind: Empowering OmniScientist with the expert perspectives and collective knowledge of human scientists. arXiv:2511.16997.
14. Discover AI. (2025). AI Dual Manifold Cognitive Architecture (Experts only), Part 1. YouTube video, 27 November 2025. https://www.youtube.com/watch?v=8GGuKOrooJA. Channel: https://www.youtube.com/@code4ai. Part 1 covers MirrorMind (arXiv:2511.16997) and PersonaAgent with GraphRAG (arXiv:2511.17467). The channel's members-only Part 2 covers EarthAgent / HTAM (arXiv:2511.17198) and the Cybernetic AI synthesis. Discover AI is a source that helped synthesize these ideas together.
