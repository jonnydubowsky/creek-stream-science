# Cybernetic AI through Dual-Ended Graph Governance: Bounding Language-Model Agents Between Knowledge Graphs and Stratified Task Hierarchies

Version 7, December 28, 2026. Document CAI-PAPER-07. Revision of CAI-PAPER-06.

Author: Jonny Dubowsky, Sense Collective (jonny@sensecollective.org)

## Abstract

Language-model agents can state unsupported facts, skip required steps, and change shared records without a trace. This work describes dual-ended graph governance, a design pattern that bounds a generative model on both sides. Knowledge graphs on the input side determine what the model may read, and a stratified task-dependency graph on the output side determines what it may do. The design follows the cybernetic account of regulation, in which a regulator needs a model of the system it regulates and enough variety to match the disturbances it meets.

The pattern is specified as a closed loop of five stages: sensing, external memory, schema-checked transformation, human review with signed provenance, and release. Perceptagon is the sensing hardware. It comprises Arduino code libraries for sensor nodes, application integration on Raspberry Pi and other single-board computers, and publish and subscribe transport of readings. It also covers calibration, including remote calibration with field researchers and government agencies. Each user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and all of their knowledge graphs. Totem is the provenance software that records what each statement is, who confirmed it, and under what capability-attenuated authority. An open watershed-monitoring curriculum with a public stream dataset is the educational case, and ShurIQ is a commercial deployment in market intelligence.

Three results are reported. First, index equations inferred from the public records of the UConn CLEAR Local Watershed Assessment Tool reproduce the stored combined index within 0.01 for 97.4% of 4,363 Connecticut local basins. Second, the published basin record is given for each of 18 access points on the Norwalk River Valley Trail, in a region of 79 scored basins. Of the 18, 12 lie in Mitigation basins and 6 in Recovery basins. Third, the implementation status is stated, with the parts a reader can inspect kept apart from author-reported tests (45 passing workspace tests in `totem-rs`; 84 integration runs with 458 assertions in FAIRStation).

The work is a design and a case study. It does not test whether human review improves the accuracy of the record, and it does not compare the architecture with a baseline. Until classroom readings are available, the station layer uses published data from the U.S. Geological Survey continuous water-quality monitor at trail access point 02.

**Keywords:** cybernetic AI; dual-ended graph governance; knowledge graphs; retrieval-augmented generation; append-only signed provenance; nanopublications; hierarchical task abstraction; second-order cybernetics; citizen science; watershed condition assessment

## 1. Introduction

A class measures a stream beside a public trail. Students record water clarity, temperature, dissolved oxygen, and canopy cover on field sheets. A reviewer at the school checks units and sources, then confirms or rejects each record on school hardware. Confirmed records join a public dataset that other classes, watershed stewards, and scientists can reuse. Volunteer programs of this kind produce usable data when protocols, training, and validation are in place [1, 47, 75].

A language model could help at several points in this work. It could transcribe field sheets, join a station to its drainage basin, or compare canopy cover across seasons. Each task exposes a documented weakness of the technology. Language models produce statements that their sources do not support [43], and they fabricate bibliographic citations [90]. Retrieval reduces the problem without removing it: commercial legal research tools built on retrieval still return false or misgrounded answers [55]. Agents that choose tools in an open loop [98] plan poorly without external checks [84], and a model's critique of its own reasoning does not reliably repair it [41]. A taxonomy built from annotated traces of multi-agent systems lists 14 failure modes, including failures of task verification [16]. Correcting a model by retraining or by editing its weights remains costly and hard to verify [99]. For the class, these weaknesses take concrete forms: an analysis run on uncalibrated readings, an invented source, or a shared record changed with no audit trail.

Partial remedies exist, and each operates outside the model. Retrieval supplies the model with checked context from an external store [29, 52]. Hierarchical task structures fix the order of steps [31, 53, 68]. Signed provenance records who asserted a statement and who confirmed it [37, 49]. Human review places a person between a model's proposal and the record [59].

Cybernetics, the study of regulation by feedback, offers one account that covers all four remedies (Sections 2.1 and 2.6). Its practical consequence concerns repair. When the system errs, an operator corrects a node, an edge, or a dependency rule in a graph, and the model weights stay unchanged.

The architecture described here has four named parts. Perceptagon is the hardware for field sensing. Totem is the software that records what each statement is, who confirmed it, and who held authority to approve it. The Dynamic Knowledge Repository (DKR) is the store that holds each user's records and knowledge graphs. ShurIQ is a commercial market-intelligence system that runs the same loop.

**Core thesis.** A language-model system is reliable enough for shared scientific records when five elements form a closed loop. The elements are physical or institutional sensing, external individual and collective knowledge graphs, a layered task hierarchy, cryptographic provenance, and explicit human review. The thesis is a design hypothesis.

### 1.1 Research question and scope

This paper asks how a generative model can take part in a workflow whose outputs must be auditable and whose steps cannot be skipped, without changing the model. It answers with a design and one case study. It does not measure whether human review makes the record more accurate, and prior studies suggest that review alone often does not (Section 2.5). The software tests were run by the author. They show that the components behave as specified, and they do not compare the design with any alternative.

### 1.2 Contributions

1.  A statement of dual-ended graph governance as a design pattern, with its sources in cybernetics, retrieval-augmented generation, and hierarchical planning (Section 2).
2.  A five-stage closed-loop architecture, with each component mapped to published capabilities and standards (Section 3).
3.  A description of the Perceptagon sensing platform, with each operation paired with established practice in open environmental sensing, volunteer monitoring, and agency calibration (Section 4).
4.  A geospatial layer built on ARIES / k.LAB and UConn CLEAR. It includes index equations inferred from the public CLEAR records and the published basin record for every access point of the Norwalk River Valley Trail (Section 5).
5.  The implementation status, with publicly inspectable material kept apart from author-reported tests, followed by limitations and a research agenda (Sections 6 to 8).

## 2. Background and related work

### 2.1 Cybernetic regulation

Wiener defined cybernetics as the study of control and communication in animals and machines, with feedback as its central mechanism [92]. Two results from that tradition bear on language-model systems. Ashby's law of requisite variety holds that a regulator can keep outcomes within bounds only if its variety matches the variety of the disturbances [5, 6]. Conant and Ashby showed that a good regulator of a system must be a model of that system [18]. Beer applied both results to organizations, in which managers attenuate incoming variety and amplify their own [10].

Second-order cybernetics adds the observer. Von Foerster distinguished the study of observed systems from the study of observing systems, in which the people who set a system's rules belong to the system described [87]. Pask's Conversation Theory models learning as a conversation in which participants reach agreement on a topic and on how it is understood [66]. His Musicolour installation is an early example of a machine that changed its own response criteria when a performer's playing became repetitive [65].

### 2.2 External memory for language models

Retrieval-augmented generation pairs the parametric memory of a model with a retrieved store that can be inspected and updated without retraining [52]. Graph-based retrieval builds an entity graph from a corpus and summarizes its communities, which supports questions about the corpus as a whole [29]. Surveys describe the wider program of joining language models to knowledge graphs [39, 63].

Two recent preprints extend external memory from documents to people.

- **Individual memory.** MirrorMind, submitted to arXiv on November 21, 2025, keeps memory outside the model at three levels. The individual level models a researcher from episodic, semantic, and persona memory. The domain level organizes disciplinary knowledge as concept graphs. The interdisciplinary level coordinates the two [100].
- **Collective memory.** PersonaAgent with GraphRAG builds a knowledge graph of user interactions, concepts, and categories. For each query it retrieves the user's own history together with similar interactions from other users [54].

The idea of a personal and shared store that grows with use predates language models. Engelbart described a dynamically evolving knowledge base with three kinds of content: intelligence collection, dialog records, and knowledge products [30]. His later writing calls this store a dynamic knowledge repository, the term adopted here.

### 2.3 Constraints on agent actions

Surveys of language-model agents organize the field around profile, memory, planning, and action [91]. The planning failures cited in Section 1 have prompted three responses.

- **External verification.** The model generates candidate plans, and external verifiers check them [44].
- **Constrained output.** Constrained decoding enforces a grammar or schema at generation time [33, 94]. The output is well formed, at a cost: strict format restrictions can lower reasoning quality [77].
- **Hierarchical decomposition.** Classical planning decomposes a task into ordered subtasks through abstraction hierarchies [68] and hierarchical task networks [31].

A third preprint, also submitted on November 21, 2025, applies hierarchical decomposition to language-model agents. Its Hierarchical Task Abstraction Mechanism (HTAM) structures a multi-agent system after the task-dependency graph of a domain, in place of social role-playing. EarthAgent is its implementation for geospatial analysis [53].

Let $G = (V, E)$ be the task-dependency graph of a domain, a directed acyclic graph in which an edge $(u, v)$ means that $u$ must complete before $v$ begins. HTAM partitions $V$ into $L$ ordered layers such that no dependency points from a higher layer to a lower one:

$$V = \bigcup_{l=1}^{L} V_l, \qquad (u, v) \in E,\; u \in V_i,\; v \in V_j \;\Rightarrow\; i \le j. \tag{1}$$

The number of layers follows from the structure of $G$. A top-down planning pass selects the active sub-agents of each layer. It starts at layer $L$ and conditions each selection on the query $Q$ and on the selections already made above:

$$S_L = \pi_L(Q), \qquad S_l = \pi_l\left(Q,\, S_{l+1}, \dots, S_L\right), \quad l = L-1, \dots, 1. \tag{2}$$

A bottom-up execution pass then composes typed outputs, from the initial inputs $Q_{in}$ of the query to the result $R$:

$$O_1 = f_{S_1}\left(Q_{in}\right), \qquad O_l = f_{S_l}\left(O_{l-1}\right), \quad l = 2, \dots, L, \qquad R = O_L. \tag{3}$$

Each layer consumes the typed output of the layer below. An operation at layer $l$ has no input until layer $l-1$ has produced one, so an agent cannot run an analysis before the calibration or preprocessing it depends on. The guarantee comes from the topology and holds whatever the model generates.

Figure 1 shows the stratification adapted to a watershed workflow. EarthAgent's own layers are data acquisition and preprocessing, data processing and analysis, and synthesis and application.

![Figure 1](figures/figure-1-htam-v6.svg)

**Figure 1.** Stratified task hierarchy for a watershed workflow under HTAM. Planning selects sub-agents from the top layer down (Eq. 2). Execution composes typed outputs from the bottom layer up (Eq. 3).

All three systems are described in preprints, and their reported results are taken here as their authors state them.

### 2.4 Provenance, belief, and authority

The W3C PROV ontology describes entities, the activities that produced them, and the agents responsible [95]. A nanopublication packages one assertion with its provenance and its publication details as named graphs [37]. Trusty URIs add a content hash to the identifier, so any change to the content changes the name [48]. Signed nanopublications can then be published through a decentralized server network [49]. These practices serve the FAIR principles for findable, accessible, interoperable, and reusable data [93]. Append-only logs that a third party can verify descend from Merkle's hash tree [58] and operate at scale in Certificate Transparency [50]. Decentralized Identifiers give a signer a key-bound name that no central registry issues [73].

Provenance records who said what. Two further questions need their own records.

- **Belief.** A truth maintenance system stores the justification for each belief and revises dependent beliefs when a justification is withdrawn [23, 27]. The logic of belief revision states the conditions that a rational revision should meet [2].
- **Authority.** A capability is an unforgeable token that both names a resource and grants rights to it [25]. Macaroons showed how the holder of such a token can narrow it before passing it on [12]. Policy languages such as Cedar make authorization rules open to automated analysis [21]. WebAssembly supplies a sandbox for metered execution of untrusted code [38].

### 2.5 Human review

Human-in-the-loop methods place people at defined points in a machine learning process, as labelers, teachers, or reviewers [59]. Review does not guarantee correction, and the evidence is consistent.

- People who monitor automated aids miss the errors an aid omits and follow the errors it commits [64, 71].
- Incorrect suggestions from a model lowered the accuracy of radiologists reading mammograms [28].
- Explanations from a model can raise acceptance of its recommendations whether or not they are correct [9].
- A meta-analysis found that human-AI combinations performed worse on average than the better of the two alone [83].
- Policy studies reach a similar conclusion about human oversight of algorithms in government [36].

Two findings bear on design. Accountability for accuracy reduces automation bias [72], which supports a named reviewer who signs each decision. Meaningful human control also requires that outcomes can be traced to a responsible person [69]. A review step is therefore a control point whose effect has to be measured.

### 2.6 Dual-ended graph governance

The term dual-ended graph governance names the combination of these elements. On the input side, graphs expand the checked state available to the model: the individual and collective memory of Section 2.2. On the output side, graphs restrict the actions available to the model: the task hierarchy of Section 2.3. Provenance and review govern what passes from the output back into memory. The cybernetic reading is direct. A language model is a generator of high variety. The input graphs give the regulator its model of the domain [18]. The task hierarchy reduces the variety of actions to those a procedure allows [5, 10]. A reviewer who can edit the graphs and rules is an observer inside the loop [87]. In each of the three source systems the language model works as a bounded transformation between structured inputs and structured outputs.

### 2.7 Limits of the pattern

Three limits follow from the definition.

- **Step order.** The task hierarchy prevents steps from running out of order. An operation can still produce a wrong output from correct inputs, and a schema check constrains the form of a record, never its truth.
- **Review.** The review step makes each decision explicit and recorded. Its accuracy is a separate matter (Section 2.5).
- **Repair.** Editing a graph is cheaper than retraining a model only for errors that a graph edit can express. An error in how the model transforms well-formed inputs lies outside that class.

## 3. Closed-loop architecture

The architecture has five stages in sequence (Figure 2). Stages 1 and 2 supply checked state to the model. Stage 3 bounds the model with schema checks and a task hierarchy. Stages 4 and 5 review, sign, and release records. Table 1 lists each component with its capabilities and reference standards.

![Figure 2](figures/figure-2-closed-loop-v6.svg)

**Figure 2.** Five-stage closed loop. Confirmed records and rule edits return to sensing and memory.

### 3.1 Stage 1: sensing and second-order hardware loops

Perceptagon is the hardware framework for environmental and participatory sensing. A Perceptagon installation has three nested feedback loops.

- **First-order loop.** Sensors measure environmental variables such as water clarity, dissolved oxygen, and water temperature. Declarative rules map observations to sound, light, or field logs.
- **Second-order loop.** Designers or educators inspect first-order behavior and change the compositional or sampling rules. Each rule edit is stored as an authored, timestamped record.
- **Third-order loop.** Civic institutions, watershed stewards, and scientists compare recorded outcomes with shared goals and adjust the target criteria.

The second loop follows second-order cybernetics [66, 87]. The third is labeled third-order here for convenience. Perceptagon records raw observations with explicit data-status tags (observed, synthetic, missing, stale, predicted) using W3C SOSA/SSN conventions [42, 97].

In the watershed program, students take their measurements at local stream stations with Perceptagon sensors and confirm the records in Totem. The open curriculum and the public stream dataset document that program. The geospatial layer (Section 5) supplies basin context for these station observations. Each station lies in a basin whose land cover and condition are known before any local reading is interpreted.

![Figure 3](figures/orbit-to-stream-bed.png)

**Figure 3.** Two scales of observation. Satellite sensing maps conditions at continental scale and flags anomalies. A local check at the stream asks two questions: whether the probe drifted from biofouling, and whether the reading a student logged was verified.

### 3.2 Stage 2: externalized individual and collective memory

Observations, field notes, and literature enter the user's Dynamic Knowledge Repository. The DKR holds the user's Totem Persona data alongside personal and shared knowledge graphs. Following MirrorMind and PersonaAgent, the DKR separates two kinds of graph. Personal trajectory edges record what an individual student, scientist, or analyst has recorded, reviewed, and confirmed. Collective domain graphs hold shared watershed ontologies, scientific citations, and community discourse graphs. Both remain inspectable and editable outside the model weights.

### 3.3 Stage 3: schema-checked transformation and stratified execution

A user poses a question or submits a raw artifact: a handwritten field sheet, a photograph, an audio recording, or a market source. A language model then performs a bounded transformation. In classroom workflows, schema-checked intake proposes a structured JSON candidate. The candidate contains a proposed ontology class, numerical readings, units, a confidence score, and a source citation. The schema is thin by design. It constrains the stored record and leaves the model's reasoning free, which may avoid the cost reported for strict output formats [77]. That expectation is untested. In multi-step scientific workflows, an HTAM hierarchy enforces prerequisite order. Data acquisition and unit calibration complete before spatial or ecological processing, and processing completes before synthesis.

### 3.4 Stage 4: human epistemic gating and signed provenance

A candidate produced by the model enters confirmed memory only after human review. A reviewer inspects the proposed record, checks units and source evidence against domain rules, and records an explicit approval, revision, or rejection. Totem writes the confirmed statement into the DKR as a W3C RDF 1.1 TriG dataset [96] organized into four named graphs: Head, assertion, provenance, and publication info. The compiled Rust `totem` binary computes a deterministic content hash (Trusty URI) and a cryptographic signature over the four graphs, following the nanopublication model [48, 49].

Totem keeps three concerns apart.

- **Meaning** is what the claim asserts.
- **Belief** is who reviewed and confirmed the claim, with a truth-maintained status [27].
- **Authority** is the set of capability-attenuated permissions that define who may approve or publish [12, 25].

Basin assessments from UConn CLEAR, Scenario Builder runs, and classroom station readings are stored as separate proposed and confirmed claims. A modeled basin score, a hypothetical land-cover scenario, and a student measurement each keep their own review history.

### 3.5 Stage 5: federated open traces and commercial demonstration

Confirmed records move into public or institutional distribution. For open science and education, `totem-atproto` bridges nanopublications with AT Protocol records [46] under RFC 3986 validation. The bridge yields research traces that can be carried between decentralized networks and verified on arrival.

For commercial decisions, ShurIQ applies the same governance pattern to brand and market intelligence. Automated workflows extract typed signals nightly. Discourse network analysis measures structural gaps, meaning weakly connected groups of topics, and modularity, meaning how cleanly the network divides into such groups. A rubric registry combines observable inputs with these graph metrics. A daily human ruling panel approves changes of state before the confirmed publication.

**Table 1.** Capability matrix. Each stack component is described in established research vocabulary and tied to reference standards and primitives.

| Component | Role in the loop | Established capabilities | Standards and primitives |
| --- | --- | --- | --- |
| Perceptagon | Physical hardware framework for sensing and participatory actuation | Second-order cybernetic feedback control with nested participant, designer, and civic loops; standardized sensor observation capture; physical-digital instrumentation | W3C SOSA/SSN JSON-LD observations; Conversation Theory [66] |
| DKR | User-owned external memory for Totem Persona data and knowledge graphs | Individual cognitive trajectory modeling; community-aware graph-grounded retrieval-augmented generation; bitemporal knowledge storage | W3C RDF 1.1 TriG named graphs; small-world associative networks |
| Totem | Software provenance and governance layer inside the DKR | Append-only signed provenance; content-addressed integrity; truth-maintained epistemic state; capability-attenuated authority; formally specified authorization; metered sandboxed execution | RDF 1.1 TriG; nanopublications and Trusty URIs [49]; RSA signatures; RFC 3986; Eclipse Biscuit; Cedar Policy; RFC 8785 JCS; Wasmi / Rhai |
| Curriculum and FAIRStation | Human-reviewed educational deployment from field sheet to signed claim | Schema-checked structured extraction; human-in-the-loop epistemic gating; hierarchical task-dependency stratification; decentralized federated publishing | JSON Schema validation; `totem` CLI; AT Protocol DID and AT-URI bridge; IPFS content identifiers |
| Geospatial layer | Top-down land-cover and basin-condition context around station observations | Spatial containment hierarchy; semantic observation of land-cover shares and condition indices; ecosystem-service source, sink, and flow modeling; append-only provenance for assessments and scenarios | OGC GeoSPARQL [61]; W3C SOSA/SSN [97]; W3C PROV-O [95]; ARIES / k.LAB [85, 86] |
| ShurIQ | Commercial market-intelligence demonstration | Automated open-source signal extraction; discourse network analysis and structural-gap detection; rubric-based longitudinal state scoring; scheduled human ruling-panel verification | Text network analysis (betweenness centrality, modularity, community detection); typed insight objects; confirmed-state publication ledgers |

## 4. Perceptagon: sensing platform operation and related practice

Perceptagon is the hardware framework that performs Stage 1 of the loop. The account below is of its design, and Section 7 gives its implementation status.

### 4.1 General operation

![Figure 4](figures/perceptagon-physical-framework.jpg)

**Figure 4.** A Perceptagon sensor station. The solar-powered enclosure is mounted on a stream rock. The hardware framework covers open-source sensor stations, mounts, enclosures, and calibration rigs.

Perceptagon operates through four cooperating parts.

1.  **Node libraries.** A collection of Arduino code libraries drives the sensors and actuators on microcontroller nodes. A node reads its sensors, applies its stored calibration coefficients, attaches a data-status tag, and emits a reading. In an installation the sensors register movement, sound, and touch. In the watershed program they measure water clarity, temperature, dissolved oxygen, and canopy cover.
2.  **Host integration.** On Raspberry Pi and other single-board computers, Perceptagon integrates with the host operating system and its applications. The host bridges nodes to the network and buffers readings during outages. It also runs the rules and compositional systems that choose a response, for example Max/MSP and SuperCollider patches alongside Arduino firmware.
3.  **Publish and subscribe transport.** Each reading is published as an event on a named topic. The shared model, the actuators, the Totem review queue, and remote partners subscribe to the topics they need. Publishers and subscribers are decoupled, so a field researcher or an agency can subscribe to a station without any change to node code.
4.  **Calibration and remote calibration.** Sensors are checked against standards before a field session. In remote calibration, a field researcher or a government agency partner subscribes to a station. The partner compares its readings with a reference instrument or a collocated agency station and publishes a correction. A calibration is a claim like any other. It is reviewed and signed under Stage 4, so every corrected reading carries the identity of the reference and of the reviewer.

### 4.2 Second-order feedback structure

Figure 5 shows the three loops of Section 3.1 in an interactive installation. In the first-order loop, sensors record observations and the shared model stores each observation as an event. The rules and compositional systems read the model and choose a response. Actuators produce sound, light, and movement, and participants perceive the change and act again. In the second-order loop, the artist or designer inspects registry and performance views and edits the rules. The third-order loop has three groups of participants.

- **Local municipal government** sets goals, permits, and public space.
- **Community groups** bring residents' needs and local knowledge.
- **Scientists and engineers** introduce sensing and environmental systems and measure impact.

An error signal formed from observed engagement and environmental outcomes returns to the rules. The shared model of Figure 5 is the point at which Perceptagon events enter the Dynamic Knowledge Repository of Stage 2.

![Figure 5](figures/figure-3-perceptagon-feedback-loop.jpg)

**Figure 5.** Perceptagon as a second-order feedback loop for interactive installations. Solid lines mark first-order control, dashed lines mark second-order observation and adjustment by the designer, and dotted lines mark third-order civic and environmental governance. The adaptive behavior follows Pask's Musicolour installation [65, 66].

### 4.3 Established practice

Each Perceptagon operation has a counterpart in programs that citizen scientists, restoration ecologists, and agencies already run (Table 2). Citizen science has a record of contributing to research and to public understanding of science [13].

**Open sensing platforms.** The EnviroDIY ModularSensors library gives environmental sensors a common interface of functions on Arduino-compatible data loggers such as the Mayfly [7]. Its loggers publish to the Monitor My Watershed data portal [40]. FieldKit provides open, modular station hardware with Arduino-compatible firmware for field science and conservation [20]. The Smart Citizen Kit pairs open sensing hardware with an online platform and a sensor analysis framework for community deployments [14].

**MIT Media Lab sensing initiatives.** The Responsive Environments group instrumented the Tidmarsh wetland restoration in Massachusetts with hundreds of custom low-power wireless sensor nodes. The group delivers the data through ChainAPI, a hypermedia web service with real-time streaming, to visual and musical interfaces that let visitors experience ecological change [57, 67]. Recent work from the same group places acoustic identification of pollinators on a low-power field recorder [17]. Tidmarsh is the closest precedent for Perceptagon. One sensor network there serves ecological research, restoration practice, and public experience.

**Publish and subscribe standards.** The OGC SensorThings API defines an MQTT extension in which a device creates an observation by publishing to a topic and a client receives updates by subscribing [62]. Its sensing entities align with the SOSA/SSN observations already used in this stack [97].

**Calibration and quality assurance.** School protocols of the GLOBE Program define calibration and quality-control steps for water transparency, temperature, and dissolved oxygen measurements [35]. The U.S. Geological Survey procedure for continuous water-quality monitors covers field calibration, record computation, and review [88]. For low-cost sensors, the U.S. Environmental Protection Agency recommends collocation, documented in a quality assurance project plan. A sensor runs beside a reference monitor for a defined period, and its data are corrected from the comparison [79]. The EPA guide addresses air sensors and is cited for the collocation method; the USGS procedure is the authority for water. Sensors left in water also face biofouling, which degrades measurements over a deployment [24].

**Volunteer data quality.** Trained volunteers can produce stream assessments comparable to professional work [32, 75], and untrained volunteers show systematic error and bias [60]. A review step that checks units and sources against domain rules responds to that evidence. Whether it is a sufficient response is untested (Section 7).

**Agency and volunteer monitoring on the Norwalk River.** The watershed already has the partners that remote calibration requires. The U.S. Geological Survey has operated a continuous water-quality station on Norwalk Harbor at the Maritime Aquarium since spring 2021 [80]. The aquarium is NRVT access point 02 (Section 5.4). Harbor Watch at Earthplace has run volunteer water-quality monitoring and pollution source track-down on the river [78]. The Connecticut Department of Energy and Environmental Protection supports volunteer monitoring of streams through a three-tier approach [19].

**Table 2.** Perceptagon operations and the established practice each one draws on or should interoperate with.

| Operation | Perceptagon | Established practice |
| --- | --- | --- |
| Node libraries | Arduino code libraries for sensor reads, stored calibration coefficients, and data-status tags | EnviroDIY ModularSensors and the Mayfly logger [7]; FieldKit firmware [20]; Smart Citizen Kit [14]; Tidmarsh sensor node [57] |
| Host integration | Raspberry Pi and other single-board computers bridge nodes, buffer readings, and run rules and compositional systems | Tidmarsh data infrastructure and ChainAPI services [67]; Smart Citizen platform [14] |
| Publish and subscribe | Each reading is an event on a named topic; model, actuators, review queue, and partners subscribe | OGC SensorThings API with MQTT publish and subscribe [62]; ChainAPI real-time streams [67]; Monitor My Watershed publishers [7] |
| Calibration | Checks against standards before a field session; coefficients stored with the node | GLOBE hydrosphere quality control [35]; USGS continuous monitor procedures [88] |
| Remote calibration | A researcher or agency subscribes, compares with a reference, and publishes a correction that Totem signs after review | EPA collocation with reference monitors and quality assurance project plans [79]; USGS station at NRVT access point 02 [80]; CT DEEP tiered volunteer monitoring [19] |
| Public experience | Actuators return sound, light, and movement to participants | Tidmarsh Living Observatory interfaces [57]; Musicolour [66] |

### 4.4 Connection to the closed loop

A Perceptagon reading leaves the node as a published event and becomes a SOSA/SSN observation in the Dynamic Knowledge Repository. It then passes the schema checks and task layers of Stage 3 and the review of Stage 4. The station identifier on each event resolves by spatial join to a CLEAR local basin (layer L2 of Figure 1). The join attaches the basin condition prior of Section 5 to every station reading. Calibration records follow the same steps, so the provenance of a published value includes the sensor, the calibration, the reference, and the reviewers.

![Figure 6](figures/ground-truth-stack-perceptagon-totem.png)

**Figure 6.** The two layers of the stack. Perceptagon, the hardware layer, sends data upward from Arduino nodes, Raspberry Pi integration, and watershed hardware, with open calibration against reference instruments. Totem, the provenance layer, keeps an append-only record inside a user's Dynamic Knowledge Repository (DKR).

## 5. Geospatial layer: ARIES semantic modeling and UConn CLEAR basin assessment

The geospatial layer extends the closed loop from station readings to the basins that contain the stations. It draws on two bodies of work: semantic modeling of ecosystem services and land-cover indices of stream condition.

### 5.1 ARIES / k.LAB

ARIES (Artificial Intelligence for Ecosystem Services) and its k.LAB modeling language express a query as "observe concept in context". An observation concept carries its units and its place and time context, and the modeling system assembles a suitable model for that context [15, 85, 86]. Its authors present the approach as a way to make scientific data and models reusable through shared semantics [8]. ARIES assigns source, sink, and flow roles to ecosystem services. It checks scale alignment across coordinate reference system, resolution, season, and units before layers are combined.

The companion software in the repository implements four components.

- A semantic GIS layer registry.
- Bitemporal canopy change detection with cloud and shadow gating.
- A model slot for riparian sediment retention and turbidity attenuation.
- A TriG provenance bundle with five named graphs.

### 5.2 UConn CLEAR Local Watershed Assessment Tool

The link between land cover and stream condition is well established. Reviews document the decline of stream biota as catchments urbanize [3, 89], and impervious cover is a widely used single predictor [70]. In a Connecticut study of 125 stream sites, none with more than 12% impervious cover upstream met the state aquatic life criteria [11]. The position of land cover relative to the channel affects how well it predicts stream indicators [45], and forested streamside buffers protect water quality and habitat [76]. Buffers also remove nitrogen, at rates that vary with their width and vegetation [56]. The CLEAR tool applies this evidence at the scale of the local basin.

CLEAR scores Connecticut local watersheds from 1 m NOAA C-CAP land cover (2016 imagery), simplified to Natural, Impervious, and Ag-like classes [51, 82]. The live basin layer contains 4,363 Connecticut local basins that average about 786 acres (the 2022 webinar reports 4,362). Each local basin is divided into two zones. The upland watershed carries the pressures from watershed land use. The 100-foot riparian buffer carries the mitigative effects of the buffer. The Watershed Condition Index (WCI) scores the upland, and the Buffer Condition Index (BCI) scores the buffer. The two combine into the Combined Condition Index (CCI), scaled from 0 (poor) to 1 (excellent).

CLEAR fitted CCI to the CT DEEP Macroinvertebrate Multi-metric Index (MMI) [34] using 160 samples from 144 sites. The webinar scatter plot reads MMI = 0.6131 × weighted CCI + 0.1972, with $R^2 = 0.4981$. The Nitrogen Enrichment Factor (EF) is the ratio of expected nitrogen load to a theoretical natural load, where 1 denotes the natural condition. The natural baseline corresponds to the reference-condition concept in stream assessment [74].

![Figure 7](figures/under-the-canopy-r2-050.png)

**Figure 7.** Conditions that land cover data do not record. A satellite beam stops at the canopy. Below it, perched culverts, subsurface strata, old mill dams, alluvial silt, and failing septic fields shape conditions on the stream bed. Land cover scores fitted against macroinvertebrates living on the stream bed explain half of the biological variation ($R^2 = 0.50$).

CLEAR assigns each basin a Recovery Category from its CCI and pairs each category with a management strategy (Table 3). The tool has four stages: Story Map, CCI Dashboard, Scenario Builder, and Strategies. Scenario Builder takes a point location, a target Recovery Category, and impervious and ag-like change in the upland and riparian zones. It returns the current, managed, and target category, the current and managed CCI, the deviation from target CCI, and the current and managed EF.

![Figure 8](figures/clear-statewide-4363-basins.png)

**Figure 8.** The UConn CLEAR public watershed assessment, which scores 4,363 local basins across Connecticut. The inset marks the southwestern cluster of 79 scored basins.

**Table 3.** CLEAR Recovery Categories, thresholds, and strategies, with basin counts for the 79 local basins of the Norwalk region (Norwalk River, Silvermine River, and Comstock Brook).

| Recovery Category | CCI range | Strategy | Norwalk region basins |
| --- | --- | --- | --- |
| Conservation | CCI ≥ 0.75 | Land conservation and riparian protection | 1 |
| Recovery | 0.43 ≤ CCI < 0.75 | Reforesting key areas and riparian restoration | 37 |
| Mitigation | CCI < 0.43 | Riparian restoration and urban tree canopy | 41 |

### 5.3 Recovered index equations

The index equations do not appear in the public CLEAR materials consulted [51, 82]. The following forms were inferred from the public schema and verified by recomputation against all 4,363 published basin records. Let $N$, $A$, and $I$ be the Natural, Ag-like, and Impervious acres of a zone, with land-cover weights of 1, 2, and 7. The zone index is

$$\text{WCI}, \text{BCI} = \frac{N}{N + 2A + 7I}, \tag{4}$$

evaluated on upland acres for WCI and on riparian acres for BCI. Both forms match the stored values within 0.005. The combined index follows a piecewise rule:

$$\text{CCI} = \begin{cases} \text{WCI} \times (1 - \text{WCI} + \text{BCI}), & \text{BCI} \ge \text{WCI}, \\ \text{WCI} - (\text{WCI} - \text{BCI}) \times (1 - \text{WCI}) \times \text{BCI}, & \text{BCI} < \text{WCI}. \end{cases} \tag{5}$$

The recomputed CCI falls within 0.01 of the stored CCI for 97.4% of basins and yields the same Recovery Category for 99.0% of basins. The enrichment factor is approximated by

$$\text{EF} \approx \exp\left(2.7642 - 2.7411\,\text{CCI}\right), \tag{6}$$

within 0.010 of the stored EF when it is evaluated on the published CCI. The choice of input matters. On the 82 basins distributed with the repository, Eq. 6 applied to the published CCI stays within 0.008 of the stored EF. Applied to the CCI recomputed by Eq. 5, it misses by as much as 0.91. The miss occurs at the one basin where Eq. 5 departs from the stored index (7300-00-2-R4: stored CCI 0.50, recomputed 0.59). Equation 6 is therefore a function of the published CCI and should not be chained to Eq. 5.

The stored `policy` value matches the published Recovery Category thresholds for all 4,363 basins. Figure 9 shows the same check on the 82 basins distributed with the repository.

![Figure 9](figures/figure-4-basin-condition-v6.svg)

**Figure 9.** Published UConn CLEAR records for the basins in the repository example database. (a) Upland and riparian condition for the 79 Norwalk region basins. Most basins sit above the dashed line of equal scores, so the riparian buffer scores higher than the upland. (b) CCI recomputed with Eqs. 4 and 5 from published land-cover acres against the published CCI for all 82 basins (79 Norwalk region, 3 Connecticut Main Stem). Of the 82 basins, 81 fall within 0.01 of the published value.

### 5.4 Worked example: the Norwalk River Valley Trail

The Norwalk River Valley Trail (NRVT) runs north from Long Island Sound at Norwalk through Wilton, Ridgefield, and Redding to Danbury. The NRVT Watershed Atlas assigns each of 18 trail access points to the CLEAR local basin that contains it. Table 4 and Figure 10 report the published CLEAR record for each access point. All values are public CLEAR records retrieved on December 24, 2026.

The 18 access points fall in 14 distinct local basins: 12 access points lie in Mitigation basins and 6 lie in Recovery basins. Condition is lowest at the urban southern end, where the three access points in basin 7300-00-3-R8 share a CCI of 0.05 and an EF of 13.83. It rises through Wilton toward the Saugatuck headwaters at the Ridgefield and Redding border (CCI 0.71).

**Table 4.** Published UConn CLEAR basin record at each NRVT access point. WCI, BCI, and EF are listed for basins inside the 79-basin Norwalk region dataset distributed with the repository. Five access points lie in adjacent regional basins, for which the atlas reports CCI and category.

| No. | Access point | Town | Local basin | Subregion | WCI | BCI | CCI | EF | Category |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 01 | Calf Pasture Beach | Norwalk | 7000-23 | Southwest Shoreline |  |  | 0.10 |  | Mitigation |
| 02 | Maritime Aquarium | Norwalk | 7300-00-3-R8 | Norwalk River | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 03 | Mathews Park | Norwalk | 7300-00-3-R8 | Norwalk River | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 04 | Union Park | Norwalk | 7300-00-3-R8 | Norwalk River | 0.04 | 0.19 | 0.05 | 13.83 | Mitigation |
| 05 | Deering Pond at Broad Street | Norwalk | 7300-00-3-L10 | Norwalk River | 0.15 | 0.54 | 0.21 | 8.92 | Mitigation |
| 06 | Grist Mill Road | Norwalk | 7300-00-3-R5 | Norwalk River | 0.17 | 0.16 | 0.17 | 9.95 | Mitigation |
| 07 | Wilton Loop south end | Wilton | 7300-13 | Norwalk River | 0.41 | 0.73 | 0.54 | 3.61 | Recovery |
| 08 | Sharp Hill Road | Wilton | 7300-13 | Norwalk River | 0.41 | 0.73 | 0.54 | 3.61 | Recovery |
| 09 | Merwin Meadows Park | Wilton | 7301-00 | Comstock Brook | 0.36 | 0.70 | 0.48 | 4.26 | Recovery |
| 10 | Twin Oaks Lane | Wilton | 7300-12 | Norwalk River | 0.35 | 0.56 | 0.42 | 5.02 | Mitigation |
| 11 | Skunk Lane | Wilton | 7300-12 | Norwalk River | 0.35 | 0.56 | 0.42 | 5.02 | Mitigation |
| 12 | Cannondale station | Wilton | 7300-00-2-R8 | Norwalk River | 0.32 | 0.39 | 0.34 | 6.25 | Mitigation |
| 13 | Allens Meadows Park | Wilton | 7300-11 | Norwalk River | 0.32 | 0.55 | 0.39 | 5.45 | Mitigation |
| 14 | Simpaug Turnpike | Ridgefield | 7300-00-2-L3 | Norwalk River | 0.45 | 0.58 | 0.51 | 3.92 | Recovery |
| 15 | Fire Hill Road | Ridgefield | 7200-03 | Saugatuck River |  |  | 0.71 |  | Recovery |
| 16 | Picketts Ridge Road | Redding | 7200-04 | Saugatuck River |  |  | 0.57 |  | Recovery |
| 17 | Tarrywile Park | Danbury | 6600-04 | Still River |  |  | 0.24 |  | Mitigation |
| 18 | Rogers Park | Danbury | 6604-02 | Sympaug Brook |  |  | 0.30 |  | Mitigation |

![Figure 10](figures/figure-5-nrvt-cci-profile-v6.svg)

**Figure 10.** Combined Condition Index of the CLEAR local basin at each of 18 NRVT access points, ordered south to north. Dashed lines mark the Recovery Category thresholds at 0.43 and 0.75. Source: UConn CLEAR basin layer, retrieved December 24, 2026.

The trail gives the course a fixed transect. Each access point is a candidate station where a class can log the four curriculum variables with Perceptagon sensors. The published basin score supplies the prior against which a confirmed reading is interpreted.

### 5.5 Published sensor readings on the trail

Until classroom readings are available, the station layer of the worked example uses published sensor data. The U.S. Geological Survey operates a continuous water-quality monitor on the Norwalk River at the Maritime Aquarium (station 410606073245700). The site is NRVT access point 02 in local basin 7300-00-3-R8 (CCI 0.05) [80, 81]. Sensors near the surface and near the bottom of the water column publish 16 continuous series, and the record begins on June 15, 2021.

Table 5 lists the most recent instantaneous values published on December 26, 2026 at 10:06 EST. The values are provisional. They describe a stratified estuary. Fresh water at the surface (salinity 0.5 PSU) lies over saline water at depth (24 PSU), and turbidity is higher at depth (16.1 FNU) than at the surface (6.0 FNU).

**Table 5.** Most recent instantaneous values at USGS station 410606073245700, Norwalk River at Maritime Aquarium, published December 26, 2026 at 10:06 EST (dissolved oxygen saturation at 10:00 EST). Provisional data.

| Parameter | Unit | Near surface | Near bottom |
| --- | --- | --- | --- |
| Water temperature | degrees Celsius | 7.4 | 9.0 |
| Dissolved oxygen | mg/L | 11.7 | 8.9 |
| Dissolved oxygen saturation | percent | 96 | 89 |
| Turbidity | FNU | 6.0 | 16.1 |
| Specific conductance at 25 degrees Celsius | µS/cm | 1,080 | 38,200 |
| Salinity | PSU | 0.5 | 24 |
| pH | standard units |  | 7.9 |
| Chlorophyll fluorescence | RFU | 1.02 | 1.36 |

The sensor series correspond to the curriculum variables. Water temperature and dissolved oxygen are measured directly. Turbidity is the sensor counterpart of the water clarity that students read with a transparency tube. Tube readings track turbidity and suspended solids, most closely within a single site [4, 22]. Canopy cover has no in-stream sensor, and the land-cover shares of the CLEAR basin record supply it.

Upstream, a gauge on the Norwalk River at South Wilton (station 01209700) has a discharge record that begins on October 1, 1990 [81]. It published a discharge of 28.3 cubic feet per second and a gage height of 1.37 feet on October 19, 2026 at 12:30 EDT. These agency records enter the Dynamic Knowledge Repository as claims attributed to the U.S. Geological Survey. They are the reference against which classroom sensors will be calibrated (Section 4.1).

### 5.6 Ontology bridge

The companion maps the CLEAR schema onto established standards (Table 6). The public ArcGIS services retrieved on December 24, 2026 comprise three items.

- The basin layer, with 119 fields, including `basin_uid`, `major`, `regional`, `subregion`, upland and riparian acres, `wci`, `bci`, `wgt_cci`, `policy`, and `ef`.
- The town layer.
- The Scenario Builder geoprocessing task.

**Table 6.** Mapping from the CLEAR schema to reference vocabularies.

| Vocabulary | Mapping |
| --- | --- |
| GeoSPARQL [61] | `major`, `regional`, `subregion`, and `basin_uid` form a `geo:sfWithin` chain; the upland watershed and the 100-foot riparian zone are zones within the local basin. |
| SOSA/SSN [97] | Land-cover shares, WCI, BCI, CCI, and EF are `sosa:Observation` records on zones or basins; classroom readings come from Perceptagon sensors; CT DEEP MMI samples are the calibration observations. |
| PROV-O [95] and nanopublications [49] | Basin assessments are `prov:Entity` records attributed to UConn CLEAR; Scenario Builder runs are `prov:Activity` records kept separate from current state; reviewer confirmations are signed assertions recorded by Totem in the user's DKR. |
| ARIES [85, 86] | The upland watershed takes the pressure source role, the riparian buffer takes the buffer sink role, and CCI and EF summarize the ecosystem-service flow. |

## 6. Implementation status

The evidence falls into two classes, and a reader can check only the first.

**Publicly inspectable.** The project repository holds the schemas, the curriculum, three RFCs, the ARIES GIS companion, the worked-example database, and the paper source. The recomputation of Section 5.3 can be repeated from the example database for 82 basins and from the live CLEAR layer for all 4,363. The GIS inspector shows 82 verified basins, a browser scenario builder, the CLEAR strategies, and the schema and ontology map. The watershed lesson plan documents the workflow from field sheet to signed claim. It includes an HTAM lesson that shows students how layered dependency locks prevent uncalibrated water-quality analysis.

**Author-reported.** The provenance kernel (the `totem-rs` workspace and its four crates) and the FAIRStation integration suite are not in the public repository. Table 7 and the signer results below are the author's own test results, and a reader cannot yet reproduce them.

**Table 7.** Author-reported automated tests of the provenance kernel and the classroom workflow. All workspace tests, formatting checks, and lints pass.

| Suite | What the tests verify | Tests | Result |
| --- | --- | --- | --- |
| totem-trig | W3C RDF 1.1 TriG parsing, serialization, and sorted N-Quads round trips | 15 | pass |
| totem-nanopub | Trusty URI generation, RSA signing, verification, and rejection of a one-byte tamper | 6 | pass |
| totem-atproto | Bidirectional AT-URI and nanopublication bridging under RFC 3986 constraints | 19 | pass |
| totem-cli | JSON stdin and stdout execution of the compiled binary | 5 | pass |
| totem-rs workspace | Standalone 1.19 MB `totem` binary across four crates | 45 | 45 pass |
| FAIRStation | Integration runs with the Rust signer invoked directly and no fallback; 458 assertions | 84 | 0 fail, 1 skip |

**Signer parity and tamper resistance.** Signing the watershed cohort test fixture transforms 26 unsigned quads (Head 4, assertion 9, provenance 9, publication info 4) into 30 signed quads. It appends 4 signature quads and drops 0 triples. The Rust and Python signers produce identical Trusty URIs under shared keys, and both reject single-byte tampering. On the stormwater ATProto bridge fixtures, projection and signing expand 30 input quads into 38 and 42 signed quads across the fixtures, with verified Trusty URI parity.

**Commercial operation.** ShurIQ runs the loop of Section 3.5 in production. Its rubrics hold five scores for each market vertical, and the ruling panel meets each morning. No data or performance measurements from this deployment are reported.



## 7. Limitations and data status

The limitations are listed in order of how much they constrain the thesis.

1.  **Human review is not evaluated.** The architecture makes review explicit, recorded, and inspectable. The effect of provenance inspection on reviewer accuracy and student reasoning has not been measured, and the literature on automation bias gives reason to measure it [71, 83]. Until then, the review step supports accountability and has no demonstrated effect on accuracy.
2.  **The software evidence cannot be reproduced.** The provenance kernel is not in the public repository, so the test counts of Table 7 are author-reported (Section 6).
3.  **No baseline.** The architecture has not been compared with an unconstrained agent on the same tasks.
4.  **Station readings.** The station layer holds provisional instantaneous values for one date from U.S. Geological Survey monitors (Section 5.5). Classroom readings will replace them when the course and workshops produce reviewed records. A separate practice file, `synthetic-creek-practice`, supports exercises and is kept apart from published readings.
5.  **Estuarine reference station.** The reference monitor at access point 02 sits in a stratified estuary (Table 5). It can serve as a calibration reference for sensors collocated at that site. Its readings do not describe the freshwater stations upstream.
6.  **Inferred equations.** Equations 4 to 6 are recovered by recomputation and are unconfirmed by CLEAR. The combined index departs from the stored value by more than 0.01 for 2.6% of basins statewide, and Eq. 6 holds only on the published CCI.
7.  **Calibration strength.** The CLEAR fit of CCI to MMI has $R^2 = 0.4981$, and the land cover dates from 2016 imagery. A basin score is a prior for a station and does not substitute for a measurement.
8.  **Sensing platform.** Section 4 describes the operating design of Perceptagon. The Perceptagon libraries are not distributed in the project repository, and no field calibration results are reported. Table 2 identifies established practice that the platform draws on or should interoperate with; it does not assert code reuse.
9.  **Commercial deployment.** ShurIQ is described as a second instance of the pattern. No data from it are reported, and no result here depends on it.
10. **Schema trade-off.** The claim that a thin schema on the stored record spares the model's reasoning is untested (Section 3.3).
11. **Source preprints.** MirrorMind, PersonaAgent with GraphRAG, and EarthAgent are described in preprints [53, 54, 100]. Their results were not reproduced for this work.
12. **Scope.** The case covers one watershed, one curriculum, and one author's implementation.

## 8. Conclusion and research agenda

Dual-ended graph governance bounds a generative model with graph structure on both sides. Knowledge graphs raise the checked state available to the model, and a stratified task-dependency graph limits the actions it may take. The output-side guarantee is the stronger of the two, because it follows from the topology: an operation that consumes a typed output cannot run until that output exists. The results a reader can check today are the recomputed CLEAR index equations and the trail transect built on them. The agenda below addresses the rest.

1.  **Measurement of human review.** Measure how explicit provenance inspection and second-order rule histories affect reviewer accuracy, student scientific reasoning, and analyst trust over repeated cycles. Include conditions in which the model's proposal is wrong, as the automation-bias studies do [28, 71].
2.  **Release of the provenance kernel.** Publish `totem-rs` and FAIRStation so that the results of Table 7 can be reproduced.
3.  **Controlled comparison.** Run the same field-sheet and workflow tasks with and without the task hierarchy and the review step. Count skipped prerequisites, unsupported statements, and unreviewed writes in each condition.
4.  **Structural evaluation of agent plans.** Apply the plan metrics of GeoPlan-bench [53] to classroom watershed workflows and to commercial research workflows. The metrics are recall, precision, and F1 on key tools, a structural score from a weighted edit distance between tool paths, and a completeness rating from pairwise comparison.
5.  **Formal verification of epistemic transitions.** Integrate Eclipse Biscuit capability attenuation and Cedar authorization policies [21] into the `totem-rs` write path, so that every belief-state transition carries a machine-checkable authority proof.
6.  **Remote calibration trial.** Collocate a Perceptagon station with the U.S. Geological Survey continuous water-quality monitor at NRVT access point 02 [80]. Publish the paired readings, and record each correction as a signed claim reviewed by a field researcher.
7.  **Geospatial ground-truth calibration.** Test whether signed classroom observations at NRVT access points update the CCI-based Recovery Category of the basins that contain the stations. Test also whether ARIES source, sink, and flow models reproduce WCI, BCI, and CCI on the same 1 m land cover.

## Data and code availability

|  |  |
| --- | --- |
| Source, schemas, curriculum | [github.com/jonnydubowsky/creek-stream-science (main)](https://github.com/jonnydubowsky/creek-stream-science) |
| Web reading edition | [cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev](https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev) |
| NRVT Watershed Atlas | [nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev](https://nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev) |
| NRVT SQLite dataset | [dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail](https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail) |
| GIS Inspector | [aries-gis-demo-v1.shuriq-concept-space.pages.dev](https://aries-gis-demo-v1.shuriq-concept-space.pages.dev) |
| USGS sensor data | [waterdata.usgs.gov/monitoring-location/USGS-410606073245700](https://waterdata.usgs.gov/monitoring-location/USGS-410606073245700) |
| CLEAR assessment tool | [s.uconn.edu/wshedtool](https://s.uconn.edu/wshedtool) |
| Research poster (PDF) | [cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/cybernetic-ai-research-poster.pdf](https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/cybernetic-ai-research-poster.pdf) |
| Interactive research poster | [cybernetic-ai-poster.apps.grok.bot](https://cybernetic-ai-poster.apps.grok.bot) |
| Discussion | [github.com/jonnydubowsky/creek-stream-science/discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) |

## Ethics statement

In the curriculum, students record stream observations that a reviewer confirms before publication. No classroom data appear here, and the station layer uses published U.S. Geological Survey values. Collection with students should pass the participating school's review process before it begins. RFC 003 in the repository proposes how site records and station coordinates are masked for privacy.

## Competing interests

The author is chief technology officer of ShurIQ, the commercial system described in Section 3.5. That system is described and is not evaluated here.

## Acknowledgments

Contributions by David Muller of Sense Collective.

The grouping of the three preprints follows a video series by Discover AI [26]. Part 1 of the series, "AI Dual Manifold Cognitive Architecture (Experts only)", covers MirrorMind and PersonaAgent with GraphRAG. The members-only Part 2 covers EarthAgent, HTAM, and the Cybernetic AI synthesis.

## References

1.  Albus, K. H., Thompson, R., Mitchell, F., Kennedy, J., and Ponette-González, A. G. (2020). Accuracy of long-term volunteer water monitoring data: A multiscale analysis from a statewide citizen science program. *PLOS ONE*, 15(1), e0227540.
2.  Alchourrón, C. E., Gärdenfors, P., and Makinson, D. (1985). On the logic of theory change: Partial meet contraction and revision functions. *Journal of Symbolic Logic*, 50(2), 510–530.
3.  Allan, J. D. (2004). Landscapes and riverscapes: The influence of land use on stream ecosystems. *Annual Review of Ecology, Evolution, and Systematics*, 35, 257–284.
4.  Anderson, P., and Davic, R. D. (2004). Use of transparency tubes for rapid assessment of total suspended solids and turbidity in streams. *Lake and Reservoir Management*, 20(2), 110–120.
5.  Ashby, W. R. (1956). *An Introduction to Cybernetics*. Chapman and Hall.
6.  Ashby, W. R. (1958). Requisite variety and its implications for the control of complex systems. *Cybernetica*, 1(2), 83–99.
7.  Aufdenkampe, A. K., Damiano, S. G., Hicks, S., and Horsburgh, J. S. (2017). EnviroDIY ModularSensors: A library to give environmental sensors a common interface of functions for use with Arduino-compatible dataloggers. American Geophysical Union Fall Meeting, poster.
8.  Balbi, S., Bagstad, K. J., Magrach, A., Sanz, M. J., Aguilar-Amuchastegui, N., Giupponi, C., and Villa, F. (2022). The global environmental agenda urgently needs a semantic web of knowledge. *Environmental Evidence*, 11, 5.
9.  Bansal, G., Wu, T., Zhou, J., Fok, R., Nushi, B., Kamar, E., Ribeiro, M. T., and Weld, D. S. (2021). Does the whole exceed its parts? The effect of AI explanations on complementary team performance. *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*.
10.  Beer, S. (1979). *The Heart of Enterprise*. Wiley.
11.  Bellucci, C. (2007). Stormwater and aquatic life: Making the connection between impervious cover and aquatic life impairments for TMDL development in Connecticut streams. *TMDL 2007 Conference Proceedings*, Water Environment Federation, from p. 1003.
12.  Birgisson, A., Politz, J. G., Erlingsson, Ú., Taly, A., Vrable, M., and Lentczner, M. (2014). Macaroons: Cookies with contextual caveats for decentralized authorization in the cloud. *Network and Distributed System Security Symposium (NDSS)*.
13.  Bonney, R., Cooper, C. B., Dickinson, J., Kelling, S., Phillips, T., Rosenberg, K. V., and Shirk, J. (2009). Citizen science: A developing tool for expanding science knowledge and scientific literacy. *BioScience*, 59(11), 977–984.
14.  Camprodon, G., González, Ó., Barberán, V., Pérez, M., Smári, V., et al. (2019). Smart Citizen Kit and Station: An open environmental monitoring system for citizen participation and scientific experimentation. *HardwareX*, October 2019.
15.  Capriolo, A., Boschetto, R. G., Mascolo, R. A., Balbi, S., and Villa, F. (2020). Biophysical and economic assessment of four ecosystem services for natural capital accounting in Italy. *Ecosystem Services*, 46, 101207.
16.  Cemri, M., Pan, M. Z., Yang, S., Agrawal, L. A., Chopra, B., Tiwari, R., Keutzer, K., Parameswaran, A., Klein, D., Ramchandran, K., Zaharia, M., Gonzalez, J. E., and Stoica, I. (2025). Why do multi-agent LLM systems fail? [arXiv:2503.13657](https://arxiv.org/abs/2503.13657).
17.  Chwalek, P., Kuronaga, M., Zhu, I., et al. (2025). High-res acoustic and environmental data to monitor *Bombus dahlbomii* amid invasive species, habitat loss. *Scientific Data*, 12, 548.
18.  Conant, R. C., and Ashby, W. R. (1970). Every good regulator of a system must be a model of that system. *International Journal of Systems Science*, 1(2), 89–97.
19.  Connecticut Department of Energy and Environmental Protection. *Volunteer Water Monitoring Program: A Tiered Approach for Volunteer-Based Monitoring of Wadeable Streams and Rivers*. [portal.ct.gov/deep](https://portal.ct.gov/deep).
20.  Conservify. *FieldKit: Open-source hardware and software for field-based environmental sensing*. [fieldkit.org](https://fieldkit.org).
21.  Cutler, J. W., Disselkoen, C., Eline, A., He, S., Headley, K., Hicks, M., Hietala, K., et al. (2024). Cedar: A new language for expressive, fast, safe, and analyzable authorization. *Proceedings of the ACM on Programming Languages*, 8(OOPSLA1). doi:10.1145/3649835.
22.  Dahlgren, R., Van Nieuwenhuyse, E., and Litton, G. (2004). Transparency tube provides reliable water-quality measurements. *California Agriculture*, 58(3), 149–153.
23.  de Kleer, J. (1986). An assumption-based TMS. *Artificial Intelligence*, 28(2), 127–162.
24.  Delauney, L., Compère, C., and Lehaitre, M. (2010). Biofouling protection for marine environmental sensors. *Ocean Science*, 6, 503–511.
25.  Dennis, J. B., and Van Horn, E. C. (1966). Programming semantics for multiprogrammed computations. *Communications of the ACM*, 9(3), 143–155.
26.  Discover AI. (2025). AI Dual Manifold Cognitive Architecture (Experts only), Part 1. YouTube video, November 27, 2025. [youtube.com/watch?v=8GGuKOrooJA](https://youtube.com/watch?v=8GGuKOrooJA). Channel: [youtube.com/@code4ai](https://youtube.com/@code4ai).
27.  Doyle, J. (1979). A truth maintenance system. *Artificial Intelligence*, 12(3), 231–272.
28.  Dratsch, T., Chen, X., Rezazade Mehrizi, M., et al. (2023). Automation bias in mammography: The impact of artificial intelligence BI-RADS suggestions on reader performance. *Radiology*, 307(4), e222176.
29.  Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., and Larson, J. (2024). From local to global: A graph RAG approach to query-focused summarization. [arXiv:2404.16130](https://arxiv.org/abs/2404.16130).
30.  Engelbart, D. C. (1992). Toward high-performance organizations: A strategic role for groupware. *Proceedings of the GroupWare '92 Conference*, Morgan Kaufmann, 77–100.
31.  Erol, K., Hendler, J., and Nau, D. S. (1994). HTN planning: Complexity and expressivity. *Proceedings of the Twelfth National Conference on Artificial Intelligence (AAAI-94)*, 1123–1128.
32.  Fore, L. S., Paulsen, K., and O'Laughlin, K. (2001). Assessing the performance of volunteers in monitoring streams. *Freshwater Biology*, 46(1), 109–123.
33.  Geng, S., Josifoski, M., Peyrard, M., and West, R. (2023). Grammar-constrained decoding for structured NLP tasks without finetuning. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP)*.
34.  Gerritsen, J., and Jessup, B. (2007). *Calibration of the Biological Condition Gradient for High Gradient Streams of Connecticut*. Tetra Tech, Inc., for the U.S. EPA Office of Science and Technology and the Connecticut Department of Environmental Protection.
35.  GLOBE Program (2014). *Hydrosphere Investigation: Sampling Procedures, Water Transparency, Water Temperature, and Dissolved Oxygen Protocols*. [globe.gov](https://globe.gov).
36.  Green, B. (2022). The flaws of policies requiring human oversight of government algorithms. *Computer Law and Security Review*, 45, 105681.
37.  Groth, P., Gibson, A., and Velterop, J. (2010). The anatomy of a nanopublication. *Information Services and Use*, 30(1–2), 51–56.
38.  Haas, A., Rossberg, A., Schuff, D. L., Titzer, B. L., Holman, M., Gohman, D., Wagner, L., Zakai, A., and Bastien, J. F. (2017). Bringing the web up to speed with WebAssembly. *Proceedings of the 38th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*.
39.  Hogan, A., Blomqvist, E., Cochez, M., d'Amato, C., de Melo, G., Gutierrez, C., et al. (2021). Knowledge graphs. *ACM Computing Surveys*, 54(4), Article 71.
40.  Horsburgh, J. S., Caraballo, J., Ramírez, M., Aufdenkampe, A. K., Arscott, D. B., and Damiano, S. G. (2019). Low-cost, open-source, and low-power: But what to do with the data? *Frontiers in Earth Science*, 7, 67.
41.  Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., and Zhou, D. (2024). Large language models cannot self-correct reasoning yet. *International Conference on Learning Representations (ICLR)*.
42.  Janowicz, K., Haller, A., Cox, S. J. D., Le Phuoc, D., and Lefrançois, M. (2019). SOSA: A lightweight ontology for sensors, observations, samples, and actuators. *Journal of Web Semantics*, 56, 1–10.
43.  Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., Madotto, A., and Fung, P. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), Article 248.
44.  Kambhampati, S., Valmeekam, K., Guan, L., Verma, M., Stechly, K., Bhambri, S., Saldyt, L., and Murthy, A. (2024). Position: LLMs can't plan, but can help planning in LLM-Modulo frameworks. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235.
45.  King, R. S., Baker, M. E., Whigham, D. F., Weller, D. E., Jordan, T. E., Kazyak, P. F., and Hurd, M. K. (2005). Spatial considerations for linking watershed land cover to ecological indicators in streams. *Ecological Applications*, 15(1), 137–153.
46.  Kleppmann, M., Frazee, P., Gold, J., Graber, J., Holmgren, D., Ivy, D., Johnson, J., Newbold, B., and Volpert, J. (2024). Bluesky and the AT Protocol: Usable decentralized social media. *Proceedings of the ACM CoNEXT-2024 Workshop on the Decentralization of the Internet*, 1–7.
47.  Kosmala, M., Wiggins, A., Swanson, A., and Simmons, B. (2016). Assessing data quality in citizen science. *Frontiers in Ecology and the Environment*, 14(10), 551–560.
48.  Kuhn, T., and Dumontier, M. (2014). Trusty URIs: Verifiable, immutable, and permanent digital artifacts for linked data. *The Semantic Web: Trends and Challenges (ESWC 2014)*, LNCS 8465, 395–410.
49.  Kuhn, T., Chichester, C., Krauthammer, M., Queralt-Rosinach, N., Verborgh, R., Giannakopoulos, G., Ngonga Ngomo, A.-C., Viglianti, R., and Dumontier, M. (2016). Decentralized provenance-aware publishing with nanopublications. *PeerJ Computer Science*, 2, e78.
50.  Laurie, B., Langley, A., and Kasper, E. (2013). *Certificate Transparency*. IETF RFC 6962.
51.  Lei-Parent, Q., and Arnold, C. (2022). An online tool to assess the health of local watersheds. UConn CLEAR Webinar Series.
52.  Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems*, 33, 9459–9474.
53.  Li, K., Wang, J., Wang, Z., Qiao, H., Zhang, W., Meng, D., and Cao, X. (2025). Designing domain-specific agents via hierarchical task abstraction mechanism. [arXiv:2511.17198](https://arxiv.org/abs/2511.17198).
54.  Liang, S., Zhang, Y., and Guo, Y. (2025). PersonaAgent with GraphRAG: Community-aware knowledge graphs for personalized LLM. [arXiv:2511.17467](https://arxiv.org/abs/2511.17467).
55.  Magesh, V., Surani, F., Dahl, M., Suzgun, M., Manning, C. D., and Ho, D. E. (2025). Hallucination-free? Assessing the reliability of leading AI legal research tools. *Journal of Empirical Legal Studies*, 22(2), 216–242.
56.  Mayer, P. M., Reynolds, S. K., McCutchen, M. D., and Canfield, T. J. (2007). Meta-analysis of nitrogen removal in riparian buffers. *Journal of Environmental Quality*, 36(4), 1172–1180.
57.  Mayton, B., Dublon, G., Russell, S., Lynch, E. F., Haddad, D. D., Ramasubramanian, V., Duhart, C., Davenport, G., and Paradiso, J. A. (2017). The networked sensory landscape: Capturing and experiencing ecological change across scales. *Presence*, 26(2), 182.
58.  Merkle, R. C. (1988). A digital signature based on a conventional encryption function. *Advances in Cryptology: CRYPTO '87*, LNCS 293, 369–378.
59.  Mosqueira-Rey, E., Hernández-Pereira, E., Alonso-Ríos, D., Bobes-Bascarán, J., and Fernández-Leal, Á. (2023). Human-in-the-loop machine learning: A state of the art. *Artificial Intelligence Review*, 56, 3005–3054.
60.  Nerbonne, J. F., and Vondracek, B. (2003). Volunteer macroinvertebrate monitoring: Assessing training needs through examining error and bias in untrained volunteers. *Journal of the North American Benthological Society*, 22(1), 152–163.
61.  Open Geospatial Consortium. (2012). *OGC GeoSPARQL: A Geographic Query Language for RDF Data*.
62.  Open Geospatial Consortium. (2021). *OGC SensorThings API Part 1: Sensing, Version 1.1*. OGC 18-088.
63.  Pan, S., Luo, L., Wang, Y., Chen, C., Wang, J., and Wu, X. (2024). Unifying large language models and knowledge graphs: A roadmap. *IEEE Transactions on Knowledge and Data Engineering*, 36(7), 3580–3599.
64.  Parasuraman, R., and Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, 52(3), 381–410.
65.  Pask, G. (1971). A comment, a case history and a plan. In J. Reichardt (Ed.), *Cybernetics, Art and Ideas*, 76–99. Studio Vista.
66.  Pask, G. (1975). *Conversation, Cognition and Learning: A Cybernetic Theory and Methodology*. Elsevier.
67.  Russell, S., and Paradiso, J. A. (2014). Hypermedia APIs for sensor data: A pragmatic approach to the Web of Things. *Proceedings of the 11th International Conference on Mobile and Ubiquitous Systems (MobiQuitous)*.
68.  Sacerdoti, E. D. (1974). Planning in a hierarchy of abstraction spaces. *Artificial Intelligence*, 5(2), 115–135.
69.  Santoni de Sio, F., and van den Hoven, J. (2018). Meaningful human control over autonomous systems: A philosophical account. *Frontiers in Robotics and AI*, 5, 15.
70.  Schueler, T. R., Fraley-McNeal, L., and Cappiella, K. (2009). Is impervious cover still important? Review of recent research. *Journal of Hydrologic Engineering*, 14(4), 309–315.
71.  Skitka, L. J., Mosier, K. L., and Burdick, M. (1999). Does automation bias decision-making? *International Journal of Human-Computer Studies*, 51(5), 991–1006.
72.  Skitka, L. J., Mosier, K. L., and Burdick, M. (2000). Accountability and automation bias. *International Journal of Human-Computer Studies*, 52(4), 701–717.
73.  Sporny, M., Longley, D., Sabadello, M., Reed, D., Steele, O., and Allen, C. (Eds.) (2022). *Decentralized Identifiers (DIDs) v1.0*. W3C Recommendation.
74.  Stoddard, J. L., Larsen, D. P., Hawkins, C. P., Johnson, R. K., and Norris, R. H. (2006). Setting expectations for the ecological condition of streams: The concept of reference condition. *Ecological Applications*, 16(4), 1267–1276.
75.  Storey, R. G., Wright-Stow, A., Kin, E., et al. (2016). Volunteer stream monitoring: Do the data quality and monitoring experience support increased community involvement in freshwater decision making? *Ecology and Society*, 21(4), 32.
76.  Sweeney, B. W., and Newbold, J. D. (2014). Streamside forest buffer width needed to protect stream water quality, habitat, and organisms: A literature review. *Journal of the American Water Resources Association*, 50(3), 560–584.
77.  Tam, Z. R., Wu, C.-K., Tsai, Y.-L., Lin, C.-Y., Lee, H.-Y., and Chen, Y.-N. (2024). Let me speak freely? A study on the impact of format restrictions on performance of large language models. *Proceedings of EMNLP 2024, Industry Track*.
78.  U.S. Environmental Protection Agency. (2017). *Nonpoint Source Success Story, Connecticut: Intensive Track-Down Work Benefits Water Quality in the Norwalk River*.
79.  U.S. Environmental Protection Agency. (2022). *The Enhanced Air Sensor Guidebook*, with the *Air Sensor Collocation Instruction Guide*. Air Sensor Toolbox, [epa.gov/air-sensor-toolbox](https://epa.gov/air-sensor-toolbox).
80.  U.S. Geological Survey, New England Water Science Center. *Continuous Water Quality Monitoring in the Norwalk River Estuary*. Station 410606073245700, Norwalk River at Norwalk Aquarium.
81.  U.S. Geological Survey. *USGS Water Data for the Nation*. Monitoring locations USGS-410606073245700 (Norwalk River at Maritime Aquarium near South Norwalk, CT) and USGS-01209700 (Norwalk River at South Wilton, CT). [waterdata.usgs.gov](https://waterdata.usgs.gov). Provisional continuous data retrieved December 26, 2026.
82.  University of Connecticut Center for Land Use Education and Research (CLEAR). *Watershed Assessment Tool*, project page. [clear.uconn.edu/projects/watershed-assessment-tool](https://clear.uconn.edu/projects/watershed-assessment-tool).
83.  Vaccaro, M., Almaatouq, A., and Malone, T. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour*, 8, 2293–2303.
84.  Valmeekam, K., Marquez, M., Sreedharan, S., and Kambhampati, S. (2023). On the planning abilities of large language models: A critical investigation. *Advances in Neural Information Processing Systems*, 36.
85.  Villa, F., Bagstad, K. J., Voigt, B., Johnson, G. W., Portela, R., Honzák, M., and Batker, D. (2014). A methodology for adaptable and robust ecosystem services assessment. *PLOS ONE*, 9(3), e91001.
86.  Villa, F., Ceroni, M., Bagstad, K., Johnson, G., and Krivov, S. (2009). ARIES (Artificial Intelligence for Ecosystem Services): A new tool for ecosystem services assessment, planning, and valuation. BioEcon conference paper.
87.  von Foerster, H. (2003). *Understanding Understanding: Essays on Cybernetics and Cognition*. Springer.
88.  Wagner, R. J., Boulger, R. W., Jr., Oblinger, C. J., and Smith, B. A. (2006). *Guidelines and Standard Procedures for Continuous Water-Quality Monitors: Station Operation, Record Computation, and Data Reporting*. U.S. Geological Survey Techniques and Methods 1-D3.
89.  Walsh, C. J., Roy, A. H., Feminella, J. W., Cottingham, P. D., Groffman, P. M., and Morgan, R. P. (2005). The urban stream syndrome: Current knowledge and the search for a cure. *Journal of the North American Benthological Society*, 24(3), 706–723.
90.  Walters, W. H., and Wilder, E. I. (2023). Fabrication and errors in the bibliographic citations generated by ChatGPT. *Scientific Reports*, 13, 14045.
91.  Wang, L., Ma, C., Feng, X., et al. (2024). A survey on large language model based autonomous agents. *Frontiers of Computer Science*, 18, 186345.
92.  Wiener, N. (1948). *Cybernetics: Or Control and Communication in the Animal and the Machine*. Technology Press and Wiley.
93.  Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018.
94.  Willard, B. T., and Louf, R. (2023). Efficient guided generation for large language models. [arXiv:2307.09702](https://arxiv.org/abs/2307.09702).
95.  World Wide Web Consortium. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.
96.  World Wide Web Consortium. (2014). *RDF 1.1 TriG: RDF Dataset Language*. W3C Recommendation.
97.  World Wide Web Consortium. (2017). *Semantic Sensor Network Ontology*. W3C Recommendation.
98.  Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., and Cao, Y. (2023). ReAct: Synergizing reasoning and acting in language models. *International Conference on Learning Representations (ICLR)*.
99.  Yao, Y., Wang, P., Tian, B., Cheng, S., Li, Z., Deng, S., Chen, H., and Zhang, N. (2023). Editing large language models: Problems, methods, and opportunities. *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing (EMNLP)*.
100.  Zeng, Q., Fan, B., Chen, Z., Ren, S., Zhou, Z., Zhang, X., Zhen, Y., Xu, F., Li, Y., and Liu, T.-Y. (2025). MirrorMind: Empowering OmniScientist with the expert perspectives and collective knowledge of human scientists. [arXiv:2511.16997](https://arxiv.org/abs/2511.16997).
