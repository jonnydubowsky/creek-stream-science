# Cybernetic AI through Dual-Ended Graph Governance: Verified Provenance, Stratified Execution, and Closed-Loop Deployment in Totem, DKR, Perceptagon, and ShurIQ

Version 6, December 26, 2026. Document CAI-PAPER-06.

Author: Jonny Dubowsky, Sense Collective (jonny@sensecollective.org)

## Abstract

A class of students stands at a local stream. They measure water clarity, temperature, dissolved oxygen, and canopy cover with field sensors, and a reviewer confirms each record on school hardware before it is published. An AI system that assists this work needs three properties: memory that can be audited, procedures that cannot be skipped, and a person who approves each result. Large language models generate fluent text, yet unconstrained probabilistic generation provides none of the three. Three preprints released on 21 November 2025 establish the basis for an approach termed dual-ended graph governance: MirrorMind stores individual cognitive history in an explicit persona graph [28], PersonaAgent with GraphRAG models collective structure in community-aware knowledge graphs [12], and EarthAgent constrains execution with a stratified task-dependency graph through a Hierarchical Task Abstraction Mechanism (HTAM) [11]. In each system the language model acts as a semantic transformation operator bounded by graph-structured inputs and topologically constrained outputs.

This paper organizes an operational cybernetic AI stack in five parts. Perceptagon is the physical sensing and actuation hardware framework grounded in second-order cybernetics: Arduino code libraries for sensor nodes, application integration on Raspberry Pi and other single-board computers, publish and subscribe transport of sensor readings, and calibration, including remote calibration with field researchers and government agencies. Totem is the software provenance layer that records what each statement is, who confirmed it, and capability-attenuated authority. Each user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and all of their knowledge graphs. An open watershed-monitoring curriculum and public stream dataset supply the educational deployment, and ShurIQ supplies a commercial demonstration in market intelligence. Automated test suites (45 passing workspace tests in `totem-rs`; 84 integration runs with 458 assertions in FAIRStation) verify that signed provenance, schema checks, and human review operate together as a repeatable loop. A geospatial layer adds basin condition context from ARIES / k.LAB semantic ecosystem-services modeling and the UConn CLEAR Local Watershed Assessment Tool, which scores 4,363 Connecticut local basins, 79 of them in the Norwalk region. The worked example reports published CLEAR records for the basins that contain 18 access points of the Norwalk River Valley Trail: 12 access points lie in Mitigation basins and 6 in Recovery basins. Until classroom readings are available, the station layer uses real published sensor data from the U.S. Geological Survey continuous water-quality monitor at trail access point 02.

**Keywords:** cybernetic AI; dual-ended graph governance; knowledge graphs; append-only signed provenance; nanopublications; hierarchical task abstraction; second-order cybernetics; truth-maintained epistemic state; geospatial intelligence; watershed condition assessment

## 1. Introduction

Consider a class at a stream beside a public trail. One group lowers a clarity tube into the water, a second group logs temperature and dissolved oxygen, and a third estimates how much of the sky the tree canopy covers. Each reading goes onto a field sheet. Back at school, a reviewer checks units and sources and confirms or rejects each record on school hardware. Confirmed records join a public dataset that other classes, watershed stewards, and scientists can reuse.

Three kinds of question arise from this loop. A stream reading raises a measurement question: was the dissolved oxygen probe calibrated that morning? Watershed geography raises a context question: how much paved surface drains toward this station, and how much runoff does it send after rain? Vegetation raises a change question: has the canopy along the bank thinned since last year? An AI assistant could help with all three, by transcribing field sheets, joining a station to its drainage basin, or comparing canopy cover across seasons.

Autonomous language-model agents frequently fail at such work because open-ended next-token generation lacks durable memory, verifiable provenance, and hard procedural constraints. An unconstrained agent that selects tools in a free-form loop can run analysis on uncalibrated data, fabricate citations, or mutate shared state without an audit trail. Retraining model weights to correct a factual or procedural error is slow, opaque, and expensive.

Cybernetic AI addresses this failure mode by embedding probabilistic generative models inside deterministic control architectures. External graphs store validated individual and collective context. External task topologies constrain the permissible execution paths. The language model translates structured graph state into fluent reasoning and candidate actions. When an agent makes a reasoning error, an operator repairs a node, an edge, or a dependency rule in the graph, and the model weights stay unchanged.

The paper names the parts of one such architecture as each is needed. The field sensors and their stations form a hardware framework called Perceptagon. The software that records what each statement is, who confirmed it, and who holds authority to approve it is called Totem. Each user's records and knowledge graphs live in a store called the Dynamic Knowledge Repository (DKR). The same pattern runs in a commercial market-intelligence system called ShurIQ.

**Core thesis.** Reliable cybernetic AI requires closing the loop between physical or institutional sensing, externalized individual and collective knowledge graphs, topologically stratified execution, cryptographic provenance, and explicit human epistemic gating.

The paper makes five contributions.

1.  It states dual-ended graph governance as a design pattern that joins state-space expansion on the input side with action-space constriction on the output side (Section 2).
2.  It describes a five-stage closed-loop architecture and maps each component to established capabilities and standards (Section 3).
3.  It describes the general operation of the Perceptagon sensing platform and pairs each operation with established practice in open environmental sensing, volunteer monitoring, and agency calibration (Section 4).
4.  It adds a geospatial layer built on ARIES / k.LAB and UConn CLEAR, recovers the unpublished CLEAR index equations by recomputation, and reports published basin records for every access point of the Norwalk River Valley Trail (Section 5).
5.  It reports the implementation evidence that currently supports the architecture, together with its limits and an open research agenda (Sections 6 to 8).

## 2. Background: dual-ended graph governance

Three research groups released concurrent preprints on 21 November 2025. Read together, they place explicit graphs on both ends of a language model.

**Individual state-space expansion.** MirrorMind models a scientist's research trajectory, publication lineage, and evolving vocabulary as an explicit persona graph outside the neural network [28]. Retrieval traverses structured edges before the language model generates text.

**Collective state-space expansion.** PersonaAgent with GraphRAG constructs community-aware knowledge graphs that combine an individual's historical behavior with summarized global interaction patterns through graph-grounded retrieval-augmented generation [12].

**Procedural action-space constriction.** EarthAgent replaces unstructured agent loops and social role-playing with HTAM [11]. HTAM partitions a domain's task-dependency graph $G = (V, E)$ into disjoint ordered layers such that every dependency points from an equal or lower layer to an equal or higher layer:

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

Perceptagon is the physical hardware framework for environmental and participatory sensing. Grounded in second-order cybernetics [16], a Perceptagon installation structures three nested feedback loops. In the first-order loop, sensors measure environmental variables such as water clarity, dissolved oxygen, and water temperature, and declarative rules map observations to sound, light, or field logs. In the second-order loop, designers or educators inspect first-order behavior and modify compositional or sampling rules, and each rule edit is stored as an authored, timestamped record. In the third-order loop, civic institutions, watershed stewards, and scientists evaluate recorded outcomes against shared goals and adjust target criteria. Perceptagon records raw observations with explicit data-status tags (observed, synthetic, missing, stale, predicted) using W3C SOSA/SSN conventions [27]. Section 4 describes the general operation of the platform.

In the watershed-monitoring loop, students measure water clarity, temperature, dissolved oxygen, and canopy cover at local stream stations with Perceptagon sensors and confirm the records in Totem. The open watershed-monitoring curriculum and public stream dataset document that program. The geospatial layer (Section 5) places top-down basin context around these bottom-up station observations, so each station sits inside a basin whose land cover and condition are known before any local reading is interpreted.

### 3.2. Stage 2: externalized individual and collective memory

Observations, field notes, and literature enter the user's Dynamic Knowledge Repository. The DKR holds the user's Totem Persona data alongside personal and shared knowledge graphs. Following MirrorMind and PersonaAgent, the DKR separates personal trajectory edges (what an individual student, scientist, or analyst has recorded, reviewed, and confirmed) from collective domain graphs (shared watershed ontologies, scientific citations, and community discourse graphs). Both memory streams remain inspectable and editable outside model weights.

### 3.3. Stage 3: schema-checked transformation and stratified execution

When a user poses a question or submits a raw artifact (a handwritten field sheet, a photograph, an audio recording, or a market source), a language model performs bounded semantic transformation. In classroom workflows, schema-checked intake proposes a structured JSON candidate that contains a proposed ontology class, numerical readings, units, a confidence score, and a source citation. In multi-step scientific workflows, an HTAM hierarchy enforces prerequisite ordering: data acquisition and unit calibration complete before spatial or ecological processing, and processing completes before synthesis.

### 3.4. Stage 4: human epistemic gating and signed provenance

No probabilistic candidate enters confirmed memory automatically. A human reviewer inspects the proposed record, checks units and source evidence against domain rules, and records an explicit approval, revision, or rejection. Totem writes the confirmed statement into the DKR as a W3C RDF 1.1 TriG dataset [26] organized into four named graphs: Head, assertion, provenance, and publication info. The compiled Rust `totem` binary computes a deterministic content hash (Trusty URI) and a cryptographic signature over the four graphs, following the nanopublication model [9].

Totem separates three concerns. Meaning is what the claim asserts. Belief is who reviewed and confirmed the claim, with truth-maintained status. Authority is the set of capability-attenuated permissions that define who may approve or publish. This separation prevents silent state corruption. Basin assessments from UConn CLEAR, Scenario Builder runs, and classroom station readings are stored as separate proposed and confirmed claims, so a modeled basin score, a hypothetical land-cover scenario, and a student measurement each keep their own review history.

### 3.5. Stage 5: federated open traces and commercial demonstration

Confirmed records move into public or institutional distribution. For open science and education, `totem-atproto` bridges nanopublications with AT Protocol records under RFC 3986 validation, which yields portable, verifiable research traces across decentralized networks. For commercial decision-making, ShurIQ applies the same governance pattern to brand and market intelligence. Automated workflows extract typed signals nightly, discourse network analysis measures structural gaps and topical modularity, a rubric registry combines observable inputs with graph-structural metrics, and a daily human ruling panel approves state deltas before confirmed publication.

**Table 1.** Capability matrix. Each stack component is described in established research vocabulary and tied to reference standards and primitives.

| Component                  | Role in the loop                                                            | Established capabilities                                                                                                                                                                                | Standards and primitives                                                                                                                    |
|----------------------------|-----------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Perceptagon                | Physical hardware framework for sensing and participatory actuation         | Second-order cybernetic feedback control with nested participant, designer, and civic loops; standardized sensor observation capture; physical-digital instrumentation                                  | W3C SOSA/SSN JSON-LD observations; Conversation Theory [16]                                                                               |
| DKR                        | User-owned external memory for Totem Persona data and knowledge graphs      | Individual cognitive trajectory modeling; community-aware graph-grounded retrieval-augmented generation; bitemporal knowledge storage                                                                   | W3C RDF 1.1 TriG named graphs; small-world associative networks                                                                             |
| Totem                      | Software provenance and governance layer inside the DKR                     | Append-only signed provenance; content-addressed integrity; truth-maintained epistemic state; capability-attenuated authority; formally specified authorization; metered sandboxed execution            | RDF 1.1 TriG; nanopublications and Trusty URIs [9]; RSA signatures; RFC 3986; Eclipse Biscuit; Cedar Policy; RFC 8785 JCS; Wasmi / Rhai   |
| Curriculum and FAIRStation | Human-reviewed educational deployment from field sheet to signed claim      | Schema-checked structured extraction; human-in-the-loop epistemic gating; hierarchical task-dependency stratification; decentralized federated publishing                                               | JSON Schema validation; `totem` CLI; AT Protocol DID and AT-URI bridge; IPFS content identifiers                                            |
| Geospatial layer           | Top-down land-cover and basin-condition context around station observations | Spatial containment hierarchy; semantic observation of land-cover shares and condition indices; ecosystem-service source, sink, and flow modeling; append-only provenance for assessments and scenarios | OGC GeoSPARQL [14]; W3C SOSA/SSN [27]; W3C PROV-O [25]; ARIES / k.LAB [22, 23]                                                      |
| ShurIQ                     | Commercial market-intelligence demonstration                                | Automated open-source signal extraction; discourse network analysis and structural-gap detection; rubric-based longitudinal state scoring; scheduled human ruling-panel verification                    | Text network analysis (betweenness centrality, modularity, community detection); typed insight objects; confirmed-state publication ledgers |

## 4. Perceptagon: sensing platform operation and related practice

Perceptagon is the hardware framework that performs Stage 1 of the loop. This section introduces its general operation, relates the operation to the nested feedback loops of Section 3.1, and pairs each operation with established practice in open environmental sensing, volunteer monitoring, and agency calibration.

### 4.1. General operation

Perceptagon operates through four cooperating parts.

1.  **Node libraries.** A collection of Arduino code libraries drives the sensors and actuators on microcontroller nodes. A node reads its sensors (movement, sound, and touch in an installation; water clarity, temperature, dissolved oxygen, and canopy cover in the watershed program), applies its stored calibration coefficients, attaches a data-status tag, and emits a reading.
2.  **Host integration.** On Raspberry Pi and other single-board computers, Perceptagon integrates with the host operating system and its applications. The host bridges nodes to the network, buffers readings during outages, and runs the rules and compositional systems that choose a response, for example Max/MSP and SuperCollider patches alongside Arduino firmware.
3.  **Publish and subscribe transport.** Each reading is published as an event on a named topic. The shared model, the actuators, the Totem review queue, and remote partners subscribe to the topics they need. Because publishers and subscribers are decoupled, a field researcher or an agency can subscribe to a station without any change to node code.
4.  **Calibration and remote calibration.** Sensors are checked against standards before a field session. In remote calibration, a field researcher or a government agency partner subscribes to a station, compares the readings from that station with a reference instrument or a collocated agency station, and publishes a correction. Under the rule of Stage 4, a calibration is a claim like any other: it enters confirmed memory after human review and is signed by Totem, so every corrected reading carries the identity of the reference and of the reviewer.

### 4.2. Second-order feedback structure

Figure 3 shows Perceptagon as a second-order feedback loop for an interactive installation. In the first-order loop, sensors record observations, the shared model stores each observation as an event, the rules and compositional systems read the model and choose a response, actuators produce sound, light, and movement, and participants perceive the change and act again. In the second-order loop, the artist or designer inspects registry and performance views and edits the rules. In the third-order loop, local municipal government sets goals, permits, and public space; community groups bring residents' needs and local knowledge; and scientists and engineers introduce sensing and environmental systems and measure impact. An error signal formed from observed engagement and environmental outcomes returns to the rules. These three loops are the nested loops of Section 3.1, and the shared model of Figure 3 is the point at which Perceptagon events enter the Dynamic Knowledge Repository of Stage 2.

![Perceptagon second-order feedback loop](figures/figure-3-perceptagon-feedback-loop.jpg)

**Figure 3.** Perceptagon as a second-order feedback loop for interactive installations. Solid lines mark first-order control, dashed lines mark second-order observation and adjustment by the designer, and dotted lines mark third-order civic and environmental governance. The adaptive behavior follows the Musicolour installation described in Conversation Theory [16].

### 4.3. Established practice

Each Perceptagon operation has a counterpart in programs that citizen scientists, restoration ecologists, and agencies already run (Table 2).

**Open sensing platforms.** The EnviroDIY ModularSensors library gives environmental sensors a common interface of functions on Arduino-compatible data loggers such as the Mayfly, and its loggers publish to the Monitor My Watershed data portal [1]. FieldKit provides open, modular station hardware with Arduino-compatible firmware for field science and conservation [6]. The Smart Citizen Kit pairs open sensing hardware with an online platform and a sensor analysis framework for community deployments [2].

**MIT Media Lab sensing initiatives.** The Responsive Environments group instrumented the Tidmarsh wetland restoration in Massachusetts with hundreds of custom low-power wireless sensor nodes, and delivers the data through ChainAPI, a hypermedia web service with real-time streaming, to visual and musical interfaces that let visitors experience ecological change [13, 17]. Recent work from the same group places acoustic identification of pollinators on a low-power field recorder [4]. Tidmarsh is the closest precedent for Perceptagon: one sensor network serves ecological research, restoration practice, and public experience at once.

**Publish and subscribe standards.** The OGC SensorThings API defines an MQTT extension in which a device creates an observation by publishing to a topic and a client receives updates by subscribing [15]. Its sensing entities align with the SOSA/SSN observations already used in this stack [27].

**Calibration and quality assurance.** School protocols of the GLOBE Program define calibration and quality-control steps for water transparency, temperature, and dissolved oxygen measurements [8]. The U.S. Geological Survey procedure for continuous water-quality monitors covers field calibration, record computation, and review [24]. For low-cost sensors, the U.S. Environmental Protection Agency recommends collocation, in which a sensor runs beside a reference monitor for a defined period and its data are corrected from the comparison, documented in a quality assurance project plan [19].

**Agency and volunteer monitoring on the Norwalk River.** The watershed already has the partners that remote calibration requires. The U.S. Geological Survey has operated a continuous water-quality station on Norwalk Harbor at the Maritime Aquarium since spring 2021 [20]; the aquarium is NRVT access point 02 (Section 5.4). Harbor Watch at Earthplace has run volunteer water-quality monitoring and pollution source track-down on the river [18], and the Connecticut Department of Energy and Environmental Protection supports volunteer monitoring of streams through a three-tier approach [5].

**Table 2.** Perceptagon operations and the established practice each one draws on or should interoperate with.

| Operation             | Perceptagon                                                                                                            | Established practice                                                                                                                                                       |
|-----------------------|------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Node libraries        | Arduino code libraries for sensor reads, stored calibration coefficients, and data-status tags                         | EnviroDIY ModularSensors and the Mayfly logger [1]; FieldKit firmware [6]; Smart Citizen Kit [2]; Tidmarsh sensor node [13]                                        |
| Host integration      | Raspberry Pi and other single-board computers bridge nodes, buffer readings, and run rules and compositional systems   | Tidmarsh data infrastructure and ChainAPI services [17]; Smart Citizen platform [2]                                                                                    |
| Publish and subscribe | Each reading is an event on a named topic; model, actuators, review queue, and partners subscribe                      | OGC SensorThings API with MQTT publish and subscribe [15]; ChainAPI real-time streams [17]; Monitor My Watershed publishers [1]                                      |
| Calibration           | Checks against standards before a field session; coefficients stored with the node                                     | GLOBE hydrosphere quality control [8]; USGS continuous monitor procedures [24]                                                                                         |
| Remote calibration    | A researcher or agency subscribes, compares with a reference, and publishes a correction that Totem signs after review | EPA collocation with reference monitors and quality assurance project plans [19]; USGS station at NRVT access point 02 [20]; CT DEEP tiered volunteer monitoring [5] |
| Public experience     | Actuators return sound, light, and movement to participants                                                            | Tidmarsh Living Observatory interfaces [13]; Musicolour [16]                                                                                                           |

### 4.4. Connection to the closed loop

A Perceptagon reading leaves the node as a published event, becomes a SOSA/SSN observation in the Dynamic Knowledge Repository, passes the schema checks and task layers of Stage 3, and reaches confirmed memory only through the human gate of Stage 4. The station identifier on each event resolves by spatial join to a CLEAR local basin (layer L2 of Figure 1), which attaches the basin condition prior of Section 5 to every station reading. Calibration records travel the same path, so the provenance of a published value includes the sensor, the calibration, the reference, and the reviewers.

## 5. Geospatial layer: ARIES semantic modeling and UConn CLEAR basin assessment

The geospatial layer extends the closed loop from station readings to the basins that contain the stations. Two bodies of academic and applied work ground this extension.

### 5.1. ARIES / k.LAB

ARIES (Artificial Intelligence for Ecosystem Services) and its k.LAB modeling language express a query as "observe concept in context". An observation concept carries its units and its place and time context, and the modeling system assembles a suitable model for that context [3, 22, 23]. ARIES assigns source, sink, and flow roles to ecosystem services and checks scale alignment across coordinate reference system, resolution, season, and units before layers are combined. The companion software in the repository implements a semantic GIS layer registry, bitemporal canopy change detection with cloud and shadow gating, a riparian sediment retention and turbidity attenuation model slot, and a TriG provenance bundle with five named graphs.

### 5.2. UConn CLEAR Local Watershed Assessment Tool

CLEAR scores Connecticut local watersheds from 1 m NOAA C-CAP land cover (2016 imagery), simplified to Natural, Impervious, and Ag-like classes [10]. The live basin layer contains 4,363 Connecticut local basins that average about 786 acres (the 2022 webinar reports 4,362). Each local basin is divided into an upland watershed, which carries the pressures from watershed land use, and a 100-foot riparian buffer, which carries the mitigative effects of the buffer. The Watershed Condition Index (WCI) scores the upland, the Buffer Condition Index (BCI) scores the buffer, and the two combine into the Combined Condition Index (CCI), scaled from 0 (poor) to 1 (excellent). CLEAR fitted CCI to the CT DEEP Macroinvertebrate Multi-metric Index (MMI) using 160 samples from 144 sites. The webinar scatter plot reads MMI = 0.6131 × weighted CCI + 0.1972, with $R^2 = 0.4981$. The Nitrogen Enrichment Factor (EF) is the ratio of expected nitrogen load to a theoretical natural load, where 1 denotes the natural condition.

CLEAR assigns each basin a Recovery Category from its CCI and pairs each category with a management strategy (Table 3). The tool has four stages: Story Map, CCI Dashboard, Scenario Builder, and Strategies. Scenario Builder takes a point location, a target Recovery Category, and impervious and ag-like change in the upland and riparian zones, and returns current, managed, and target category, current and managed CCI, deviation from target CCI, and current and managed EF.

**Table 3.** CLEAR Recovery Categories, thresholds, and strategies, with basin counts for the 79 local basins of the Norwalk region (Norwalk River, Silvermine River, and Comstock Brook).

| Recovery Category | CCI range          | Strategy                                       | Norwalk region basins |
|-------------------|--------------------|------------------------------------------------|-----------------------|
| Conservation      | CCI ≥ 0.75         | Land conservation and riparian protection      | 1                     |
| Recovery          | 0.43 ≤ CCI \< 0.75 | Reforesting key areas and riparian restoration | 37                    |
| Mitigation        | CCI \< 0.43        | Riparian restoration and urban tree canopy     | 41                    |

### 5.3. Recovered index equations

CLEAR does not publish the index equations. The following forms were inferred from the public schema and verified by recomputation against all 4,363 published basin records. With $N$, $A$, and $I$ the Natural, Ag-like, and Impervious acres of a zone, and land-cover weights of 1, 2, and 7, the zone index is

$$\mathrm{WCI},\ \mathrm{BCI} \;=\; \frac{N}{N + 2A + 7I}, \tag{4}$$

evaluated on upland acres for WCI and on riparian acres for BCI. Both forms match the stored values within 0.005. The combined index follows a piecewise rule:

$$\mathrm{CCI} = \begin{cases} \mathrm{WCI} \times (1 - \mathrm{WCI} + \mathrm{BCI}), & \mathrm{BCI} \ge \mathrm{WCI},\[3pt] \mathrm{WCI} - (\mathrm{WCI} - \mathrm{BCI}) \times (1 - \mathrm{WCI}) \times \mathrm{BCI}, & \mathrm{BCI} < \mathrm{WCI}. \end{cases} \tag{5}$$

The recomputed CCI falls within 0.01 of the stored CCI for 97.4% of basins and yields the same Recovery Category for 99.0% of basins. The enrichment factor is approximated by

$$\mathrm{EF} \approx \exp\left(2.7642 - 2.7411\,\mathrm{CCI}\right), \tag{6}$$

within 0.010 of the stored EF. The stored `policy` value matches the published Recovery Category thresholds for all 4,363 basins. Figure 4 shows the same check on the 82 basins distributed with the repository.

![basins](figures/figure-4-basin-condition.svg)

**Figure 4.** Published UConn CLEAR records for the basins in the repository example database. (a) Upland and riparian condition for the 79 Norwalk region basins; most basins sit above the dashed line of equal scores, so the riparian buffer scores higher than the upland. (b) CCI recomputed with Eqs. 4 and 5 from published land-cover acres against the published CCI for all 82 basins (79 Norwalk region, 3 Connecticut Main Stem).

### 5.4. Worked example: the Norwalk River Valley Trail

The Norwalk River Valley Trail (NRVT) runs north from Long Island Sound at Norwalk through Wilton, Ridgefield, and Redding to Danbury. The NRVT Watershed Atlas assigns each of 18 trail access points to the CLEAR local basin that contains it. Table 4 and Figure 5 report the published CLEAR record for each access point. All values are public CLEAR records retrieved on 2026-12-24. The 18 access points fall in 14 distinct local basins: 12 access points lie in Mitigation basins and 6 lie in Recovery basins. Condition is lowest at the urban southern end, where the three access points in basin 7300-00-3-R8 share a CCI of 0.05 and an EF of 13.83, and rises through Wilton toward the Saugatuck headwaters at the Ridgefield and Redding border (CCI 0.71).

**Table 4.** Published UConn CLEAR basin record at each NRVT access point. WCI, BCI, and EF are listed for basins inside the 79-basin Norwalk region dataset distributed with the repository; five access points lie in adjacent regional basins, for which the atlas reports CCI and category.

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

![nrvt_profile](figures/figure-5-nrvt-cci-profile.svg)

**Figure 5.** Combined Condition Index of the CLEAR local basin at each of 18 NRVT access points, ordered south to north. Dashed lines mark the Recovery Category thresholds at 0.43 and 0.75. Source: UConn CLEAR basin layer, retrieved 2026-12-24.

The trail gives the course a fixed transect. Each access point is a candidate station where a class can log water clarity, temperature, dissolved oxygen, and canopy cover with Perceptagon sensors. The published basin score supplies the prior against which a confirmed reading is interpreted, and the Dynamic Knowledge Repository stores the basin assessment and the station reading as separate claims, each with a provenance record kept by Totem.

### 5.5. Published sensor readings on the trail

Until classroom readings are available, the station layer of the worked example uses real published sensor data. The U.S. Geological Survey operates a continuous water-quality monitor on the Norwalk River at the Maritime Aquarium (station 410606073245700), which is NRVT access point 02 in local basin 7300-00-3-R8 (CCI 0.05) [20, 21]. Sensors near the surface and near the bottom of the water column publish 16 continuous series, and the record begins on 2021-06-15. Table 5 lists the most recent instantaneous values published on 2026-12-26 at 10:06 EST. The values are provisional. They describe a stratified estuary: fresh water at the surface (salinity 0.5 PSU) lies over saline water at depth (24 PSU), and turbidity is higher at depth (16.1 FNU) than at the surface (6.0 FNU).

**Table 5.** Most recent instantaneous values at USGS station 410606073245700, Norwalk River at Maritime Aquarium, published 2026-12-26 at 10:06 EST (dissolved oxygen saturation at 10:00 EST). Provisional data.

| Parameter                                  | Unit            | Near surface | Near bottom |
|--------------------------------------------|-----------------|--------------|-------------|
| Water temperature                          | degrees Celsius | 7.4          | 9.0         |
| Dissolved oxygen                           | mg/L            | 11.7         | 8.9         |
| Dissolved oxygen saturation                | percent         | 96           | 89          |
| Turbidity                                  | FNU             | 6.0          | 16.1        |
| Specific conductance at 25 degrees Celsius | µS/cm           | 1,080        | 38,200      |
| Salinity                                   | PSU             | 0.5          | 24          |
| pH                                         | standard units  |              | 7.9         |
| Chlorophyll fluorescence                   | RFU             | 1.02         | 1.36        |

The sensor series correspond to the curriculum variables. Water temperature and dissolved oxygen are measured directly, and turbidity is the sensor counterpart of the water clarity that students read with a transparency tube. Canopy cover has no in-stream sensor; the land-cover shares of the CLEAR basin record supply it. Upstream, the gauge on the Norwalk River at South Wilton (station 01209700) published a discharge of 28.3 cubic feet per second and a gage height of 1.37 feet on 2026-10-19 at 12:30 EDT, from a discharge record that begins on 1990-10-01 [21]. These agency records enter the Dynamic Knowledge Repository as claims attributed to the U.S. Geological Survey, and they are the reference against which classroom sensors will be calibrated (Section 4.1).

### 5.6. Ontology bridge

The companion maps the CLEAR schema onto established standards (Table 6). The public ArcGIS services retrieved on 2026-12-24 comprise the basin layer (119 fields, including `basin_uid`, `major`, `regional`, `subregion`, upland and riparian acres, `wci`, `bci`, `wgt_cci`, `policy`, and `ef`), the town layer, and the Scenario Builder geoprocessing task.

**Table 6.** Mapping from the CLEAR schema to reference vocabularies.

| Vocabulary                               | Mapping                                                                                                                                                                                                                                      |
|------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GeoSPARQL [14]                         | `major`, `regional`, `subregion`, and `basin_uid` form a `geo:sfWithin` chain; the upland watershed and the 100-foot riparian zone are zones within the local basin.                                                                         |
| SOSA/SSN [27]                          | Land-cover shares, WCI, BCI, CCI, and EF are `sosa:Observation` records on zones or basins; classroom readings come from Perceptagon sensors; CT DEEP MMI samples are the calibration observations.                                          |
| PROV-O [25] and nanopublications [9] | Basin assessments are `prov:Entity` records attributed to UConn CLEAR; Scenario Builder runs are `prov:Activity` records kept separate from current state; reviewer confirmations are signed assertions recorded by Totem in the user's DKR. |
| ARIES [22, 23]                         | The upland watershed takes the pressure source role, the riparian buffer takes the buffer sink role, and CCI and EF summarize the ecosystem-service flow.                                                                                    |

## 6. Implementation evidence

Current software builds verify the core primitives and the end-to-end workflow. Table 7 summarizes the automated test results.

**Table 7.** Automated verification of the provenance kernel and the classroom workflow. All workspace tests, formatting checks, and lints pass.

| Suite              | What the tests verify                                                                  | Tests | Result         |
|--------------------|----------------------------------------------------------------------------------------|-------|----------------|
| totem-trig         | W3C RDF 1.1 TriG parsing, serialization, and sorted N-Quads round trips                | 15    | pass           |
| totem-nanopub      | Trusty URI generation, RSA signing, verification, and rejection of a one-byte tamper   | 6     | pass           |
| totem-atproto      | Bidirectional AT-URI and nanopublication bridging under RFC 3986 constraints           | 19    | pass           |
| totem-cli          | JSON stdin and stdout execution of the compiled binary                                 | 5     | pass           |
| totem-rs workspace | Standalone 1.19 MB `totem` binary across four crates                                   | 45    | 45 pass        |
| FAIRStation        | Integration runs with the Rust signer invoked directly and no fallback; 458 assertions | 84    | 0 fail, 1 skip |

**Signer parity and tamper resistance.** Signing the watershed cohort test fixture transforms 26 unsigned quads (Head 4, assertion 9, provenance 9, publication info 4) into 30 signed quads by appending 4 signature quads with 0 dropped triples. The Rust and Python signers produce identical Trusty URIs under shared keys, and both reject single-byte tampering. On the stormwater ATProto bridge fixtures, projection and signing expand 30 input quads into 38 and 42 signed quads across the fixtures, with verified Trusty URI parity.

**Curriculum grounding.** The watershed lesson plan documents the workflow from field sheet to signed claim and includes an HTAM lesson that shows students how layered dependency locks prevent uncalibrated water-quality analysis.

**Commercial operation.** ShurIQ production workflows operate over five-dimension vertical rubrics that combine observable market inputs with discourse-graph structural metrics, and pair nightly automated signal extraction with morning human ruling-panel approval before confirmed state updates.

**Geospatial verification.** The live CLEAR basin layer exposes 4,363 Connecticut local basins with WCI, BCI, CCI, Recovery Category, and EF, and all stored Recovery Categories match the published thresholds. The GIS inspector shows 82 verified basins, a browser scenario builder, the CLEAR strategies, and the schema and ontology map.

## 7. Limitations and data status

1.  **Station readings.** Station observations are real published sensor data from the U.S. Geological Survey, reported as provisional instantaneous values for one date. Classroom readings will replace them as the station layer when the course and workshops produce reviewed records. A separate practice file, `synthetic-creek-practice`, supports exercises and is kept apart from published readings.
2.  **Inferred equations.** Equations 4 to 6 are recovered by recomputation and are unconfirmed by CLEAR. The combined index departs from the stored value by more than 0.01 for 2.6% of basins statewide.
3.  **Calibration strength.** The CLEAR fit of CCI to MMI has $R^2 = 0.4981$, and the land cover dates from 2016 imagery. A basin score is a prior for a station and does not substitute for a measurement.
4.  **Scope of verification.** The evidence in Section 6 consists of software tests. The effect of provenance inspection on reviewer accuracy and student reasoning has not been measured.
5.  **Sensing platform.** Section 4 describes the operating design of Perceptagon. The Perceptagon libraries are not distributed in the project repository, and no field calibration results are reported. Table 2 identifies established practice that the platform draws on or should interoperate with; it does not assert code reuse.

## 8. Open research agenda

1.  **Formal verification of epistemic transitions.** Integrate Eclipse Biscuit capability attenuation and Cedar authorization policies into the `totem-rs` write path so that every belief-state transition carries a machine-checkable authority proof.
2.  **Structural evaluation of agent plans.** Apply the Weighted Structural Edit Distance of GeoPlan-bench [11] to classroom watershed workflows and to commercial research pipelines.
3.  **Longitudinal human-review calibration.** Measure how explicit provenance inspection and second-order rule histories affect reviewer accuracy, student scientific reasoning, and analyst trust over repeated cycles.
4.  **Remote calibration trial.** Collocate a Perceptagon station with the U.S. Geological Survey continuous water-quality monitor at NRVT access point 02 [20], publish the paired readings, and record each correction as a signed claim reviewed by a field researcher.
5.  **Geospatial ground-truth calibration.** Test whether signed classroom observations of water clarity, dissolved oxygen, temperature, and canopy cover at NRVT access points update the CCI-based Recovery Category of the basins that contain the stations, and whether ARIES source, sink, and flow models reproduce WCI, BCI, and CCI on the same 1 m land cover.

## Data and code availability

| Resource                    | Location                                                                                |
|-----------------------------|-----------------------------------------------------------------------------------------|
| Source, schemas, curriculum | github.com/jonnydubowsky/creek-stream-science (main)                                    |
| Web reading edition         | cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev                                   |
| NRVT Watershed Atlas        | nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev                                  |
| NRVT SQLite dataset         | dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail                      |
| GIS Inspector               | aries-gis-demo-v1.shuriq-concept-space.pages.dev                                        |
| USGS sensor data            | waterdata.usgs.gov/monitoring-location/USGS-410606073245700                             |
| CLEAR assessment tool       | s.uconn.edu/wshedtool                                                                   |
| Research poster (PDF)       | cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/cybernetic-ai-research-poster.pdf |
| Interactive research poster | cybernetic-ai-poster.apps.grok.bot                                                      |
| Discussion                  | github.com/jonnydubowsky/creek-stream-science/discussions                               |

## Acknowledgments

Contributions by David Muller of Sense Collective.

Discover AI is a source that helped bring these ideas together [7]. Part 1 of its series, "AI Dual Manifold Cognitive Architecture (Experts only)", covers MirrorMind and PersonaAgent with GraphRAG. The members-only Part 2 covers EarthAgent, HTAM, and the Cybernetic AI synthesis.

## References

1.  Aufdenkampe, A. K., Damiano, S. G., Hicks, S., and Horsburgh, J. S. (2017). EnviroDIY ModularSensors: A library to give environmental sensors a common interface of functions for use with Arduino-compatible dataloggers. American Geophysical Union Fall Meeting, poster.
2.  Camprodon, G., González, Ó., Barberán, V., Pérez, M., Smári, V., et al. (2019). Smart Citizen Kit and Station: An open environmental monitoring system for citizen participation and scientific experimentation. *HardwareX*, October 2019.
3.  Capriolo, A., Boschetto, R. G., Mascolo, R. A., Balbi, S., and Villa, F. (2020). Biophysical and economic assessment of four ecosystem services for natural capital accounting in Italy. *Ecosystem Services*, 46, 101207.
4.  Chwalek, P., Kuronaga, M., Zhu, I., et al. (2025). High-res acoustic and environmental data to monitor *Bombus dahlbomii* amid invasive species, habitat loss. *Scientific Data*, 12, 548.
5.  Connecticut Department of Energy and Environmental Protection. *Volunteer Water Monitoring Program: A Tiered Approach for Volunteer-Based Monitoring of Wadeable Streams and Rivers*. portal.ct.gov/deep.
6.  Conservify. *FieldKit: Open-source hardware and software for field-based environmental sensing*. fieldkit.org.
7.  Discover AI. (2025). AI Dual Manifold Cognitive Architecture (Experts only), Part 1. YouTube video, 27 November 2025. youtube.com/watch?v=8GGuKOrooJA. Channel: youtube.com/@code4ai.
8.  GLOBE Program (2014). *Hydrosphere Investigation: Sampling Procedures, Water Transparency, Water Temperature, and Dissolved Oxygen Protocols*. globe.gov.
9.  Kuhn, T., Chichester, C., Krauthammer, M., Queralt-Rosinach, N., Verborgh, R., Giannakopoulos, G., Ngonga Ngomo, A.-C., Viglianti, R., and Dumontier, M. (2016). Decentralized provenance-aware publishing with nanopublications. *PeerJ Computer Science*, 2, e78.
10. Lei-Parent, Q., and Arnold, C. (2022). An online tool to assess the health of local watersheds. UConn CLEAR Webinar Series.
11. Li, K., Wang, J., Wang, Z., Qiao, H., Zhang, W., Meng, D., and Cao, X. (2025). Designing domain-specific agents via hierarchical task abstraction mechanism. arXiv:2511.17198.
12. Liang, S., Zhang, Y., and Guo, Y. (2025). PersonaAgent with GraphRAG: Community-aware knowledge graphs for personalized LLM. arXiv:2511.17467.
13. Mayton, B., Dublon, G., Russell, S., Lynch, E. F., Haddad, D. D., Ramasubramanian, V., Duhart, C., Davenport, G., and Paradiso, J. A. (2017). The networked sensory landscape: Capturing and experiencing ecological change across scales. *Presence*, 26(2), 182.
14. Open Geospatial Consortium. (2012). *OGC GeoSPARQL: A Geographic Query Language for RDF Data*.
15. Open Geospatial Consortium. (2021). *OGC SensorThings API Part 1: Sensing, Version 1.1*. OGC 18-088.
16. Pask, G. (1975). *Conversation, Cognition and Learning: A Cybernetic Theory and Methodology*. Elsevier.
17. Russell, S., and Paradiso, J. A. (2014). Hypermedia APIs for sensor data: A pragmatic approach to the Web of Things. *Proceedings of the 11th International Conference on Mobile and Ubiquitous Systems (MobiQuitous)*.
18. U.S. Environmental Protection Agency. (2017). *Nonpoint Source Success Story, Connecticut: Intensive Track-Down Work Benefits Water Quality in the Norwalk River*.
19. U.S. Environmental Protection Agency. (2022). *The Enhanced Air Sensor Guidebook*, with the *Air Sensor Collocation Instruction Guide*. Air Sensor Toolbox, epa.gov/air-sensor-toolbox.
20. U.S. Geological Survey, New England Water Science Center. *Continuous Water Quality Monitoring in the Norwalk River Estuary*. Station 410606073245700, Norwalk River at Norwalk Aquarium.
21. U.S. Geological Survey. *USGS Water Data for the Nation*. Monitoring locations USGS-410606073245700 (Norwalk River at Maritime Aquarium near South Norwalk, CT) and USGS-01209700 (Norwalk River at South Wilton, CT). waterdata.usgs.gov. Provisional continuous data retrieved 2026-12-26.
22. Villa, F., Ceroni, M., Bagstad, K., Johnson, G., and Krivov, S. (2009). ARIES (Artificial Intelligence for Ecosystem Services): A new tool for ecosystem services assessment, planning, and valuation. BioEcon conference paper.
23. Villa, F., Bagstad, K. J., Voigt, B., Johnson, G. W., Portela, R., Honzák, M., and Batker, D. (2014). A methodology for adaptable and robust ecosystem services assessment. *PLOS ONE*, 9(3), e91001.
24. Wagner, R. J., Boulger, R. W., Jr., Oblinger, C. J., and Smith, B. A. (2006). *Guidelines and Standard Procedures for Continuous Water-Quality Monitors: Station Operation, Record Computation, and Data Reporting*. U.S. Geological Survey Techniques and Methods 1-D3.
25. World Wide Web Consortium. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.
26. World Wide Web Consortium. (2014). *RDF 1.1 TriG: RDF Dataset Language*. W3C Recommendation.
27. World Wide Web Consortium. (2017). *Semantic Sensor Network Ontology*. W3C Recommendation.
28. Zeng, Q., Fan, B., Chen, Z., Ren, S., Zhou, Z., Zhang, X., Zhen, Y., Xu, F., Li, Y., and Liu, T.-Y. (2025). MirrorMind: Empowering OmniScientist with the expert perspectives and collective knowledge of human scientists. arXiv:2511.16997.
