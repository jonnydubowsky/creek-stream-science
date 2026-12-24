# Cybernetic AI through Dual-Ended Graph Governance: A Research Synthesis of Totem, Dynamic Knowledge Repositories, Perceptagon, and ShurIQ

## 1. Problem Statement and Cybernetic Thesis

Autonomous language-model agents frequently fail in scientific fieldwork, classroom inquiry, and commercial intelligence because open-ended next-token generation lacks durable memory, verifiable provenance, and hard procedural constraints. When an unconstrained agent selects tools in a free-form loop, it can run analysis on uncalibrated data, fabricate citations, or mutate shared state without an audit trail. Re-training model weights to correct a factual or procedural error is slow, opaque, and expensive.

Cybernetic AI addresses this failure mode by embedding probabilistic generative models inside deterministic control architectures. Three research groups released concurrent preprints on November 21, 2025 that establish the theoretical basis for dual-ended graph governance:

1. **Individual Cognitive State-Space Expansion (MirrorMind):** Zeng et al. (2025, arXiv:2511.16997) model a scientist's personal research trajectory, publication lineage, and evolving vocabulary as an explicit persona graph outside the neural network. The retrieval algorithm traverses structured edges before the language model generates text.
2. **Collective Memory State-Space Expansion (PersonaAgent with GraphRAG):** Liang et al. (2025, arXiv:2511.17467) construct community-aware knowledge graphs that combine an individual's historical behavior with summarized global interaction patterns through graph-grounded retrieval-augmented generation.
3. **Procedural Action-Space Constriction (EarthAgent and HTAM):** Li et al. (2025, arXiv:2511.17198) replace unstructured agent loops and social role-playing with a Hierarchical Task Abstraction Mechanism (HTAM). HTAM partitions a domain's task-dependency graph $G = (V, E)$ into disjoint ordered layers $V = \bigcup_{l=1}^{L} V_l$ such that every dependency $(u, v) \in E$ with $u \in V_i$ and $v \in V_j$ satisfies $i \le j$. A top-down planning pass selects active sub-agents $S_l = \pi_l(Q, S_{l+1}, \dots, S_L)$ from layer $L$ to layer $1$, and a bottom-up execution pass composes typed outputs $O_l = f_{S_l}(O_{l-1})$ from layer $1$ to layer $L$. Because layer $2$ functions require layer $1$ output objects, the agent cannot skip prerequisite calibration or preprocessing.

Across this trilogy, the language model operates as a bounded semantic transformation function. External graphs store validated individual and collective context; external task topologies constrain permissible execution paths; the language model translates structured graph state into fluent reasoning and candidate actions. When an agent makes a reasoning error, an operator repairs a node, edge, or dependency rule in the graph without re-training the model.

**Core Thesis:** Reliable cybernetic AI requires closing the loop between physical or institutional sensing, externalized individual and collective knowledge graphs, topologically stratified execution, cryptographic provenance, and explicit human epistemic gating. The integrated stack of **Perceptagon**, **Totem**, the **Dynamic Knowledge Repository (DKR)**, **FAIRStation**, and **ShurIQ** demonstrates that this architecture operates in both public science education and commercial intelligence production. The sensing side of this loop now includes geospatial layers, namely land cover, riparian buffers, and basin condition indices, alongside station readings.

## 2. Capability Matrix in Established Research Vocabulary

To support rigorous academic evaluation and graduate capstone research, each component of the stack maps directly to established capabilities in computer science, distributed systems, knowledge representation, and cybernetics.

| Stack Component | Role in Cybernetic Loop | Established Technical Capabilities | Reference Standards and Primitives |
| :--- | :--- | :--- | :--- |
| **Perceptagon** | Physical hardware framework for sensing and participatory actuation | Second-order cybernetic feedback control (nested participant, designer, and civic loops); standardized sensor observation capture; physical-digital instrumentation | W3C SOSA/SSN JSON-LD observations; Gordon Pask's Musicolour and Conversation Theory (Pask, 1975) |
| **Dynamic Knowledge Repository (DKR)** | User-owned external memory for Totem Persona data and knowledge graphs | Individual cognitive trajectory modeling (persona graphs); community-aware graph-grounded retrieval-augmented generation (GraphRAG); bitemporal knowledge storage | W3C RDF 1.1 TriG named graphs; small-world associative networks for ideation |
| **Totem (`totem-rs`)** | Software provenance and governance layer recording statements and confirmations | Append-only signed provenance; content-addressed cryptographic integrity; truth-maintained epistemic state; capability-attenuated authority; formally specified authorization; metered sandboxed execution | W3C RDF 1.1 TriG; Nanopublications and Trusty URIs (Kuhn et al., 2016); RSA signatures; RFC 3986 URI validation; Eclipse Biscuit; Cedar Policy; RFC 8785 JCS; Wasmi / Rhai |
| **FAIRStation and Creek Stream-Science Unit** | Human-reviewed educational deployment from field sheet to signed claim | Schema-checked structured extraction; human-in-the-loop epistemic gating; hierarchical task-dependency stratification (HTAM); decentralized federated publishing | JSON Schema validation; `totem` CLI binary; AT Protocol (ATProto) DID/AT-URI bridge; IPFS content identifiers (CIDs) |
| **ShurIQ** | Commercial intelligence demonstration | Automated open-source signal extraction; discourse network analysis and structural-gap detection; rubric-based longitudinal state scoring; scheduled human ruling-panel verification | InfraNodus text network analysis (betweenness centrality, modularity, community detection); typed InsightObjects; confirmed-state publication ledgers |
| **Geospatial companion with UConn CLEAR basin metrics** | Top-down land-cover and basin-condition context around bottom-up classroom station observations | Spatial containment hierarchy; semantic observation of land-cover shares and condition indices; ecosystem-service source, sink and flow modeling; append-only provenance for assessments and scenarios | OGC GeoSPARQL (`geo:Feature`, `geo:sfWithin`); W3C SOSA/SSN; W3C PROV-O; Nanopublications; ARIES / k.LAB |

## 3. Closed-Loop Cybernetic Architecture

The framework organizes intelligence into five sequential stages that couple state-space expansion on the input side with action-space constriction and cryptographic accountability on the output side.

### Stage 1: Sensing and Second-Order Hardware Loops (Perceptagon)

Perceptagon provides the physical hardware framework for environmental and participatory sensing. Grounded in second-order cybernetics, a Perceptagon installation structures three nested feedback loops:

- **First-order loop:** Sensors measure environmental variables (such as stream turbidity, dissolved oxygen, and water temperature) and participant presence, while declarative rules map observations to sound, light, or field logs.
- **Second-order loop:** Designers or educators inspect first-order behavior and modify compositional or sampling rules, storing each rule edit as an authored, timestamped record.
- **Third-order loop:** Civic institutions, watershed stewards, and scientists evaluate recorded outcomes against shared goals and adjust target criteria.

Perceptagon records raw observations with explicit data-status tags (observed, synthetic, missing, stale, predicted) using W3C SOSA/SSN conventions.

In the watershed-monitoring loop, students log water clarity, temperature, dissolved oxygen, and canopy cover at stream stations and check the records on school hardware. Creek is the open watershed curriculum and public dataset for that loop. The geospatial companion places top-down geospatial context around these bottom-up station observations. UConn CLEAR's Local Watershed Assessment Tool divides each Connecticut local basin into an upland watershed and a 100-foot riparian buffer, measures the share of Natural, Impervious, and Ag-like land cover from 1 m NOAA C-CAP data, and reports basin condition indices for both zones. ARIES / k.LAB semantic modeling reads the upland watershed as a pressure source, the riparian buffer as a buffer sink, and the combined indices as the ecosystem-service flow summary. Each classroom station therefore sits inside a basin whose land cover and condition are known before any local reading is interpreted.

### Stage 2: Externalized Individual and Collective Memory (DKR)

Observations, field notes, and literature enter the user's Dynamic Knowledge Repository (DKR). The DKR holds the user's Totem Persona data alongside their personal and shared knowledge graphs. Mirroring MirrorMind and PersonaAgent, the DKR separates personal trajectory edges (what an individual student, scientist, or analyst has recorded, reviewed, and confirmed) from collective domain graphs (shared watershed ontologies, scientific citations, and community discourse graphs). Both memory streams remain inspectable and editable outside model weights.

### Stage 3: Schema-Checked Semantic Transformation and Stratified Execution

When a user poses a question or submits a raw artifact (a handwritten field sheet, photograph, audio recording, or market source), a language model performs bounded semantic transformation. In classroom workflows, schema-checked AI intake proposes a structured JSON candidate containing a proposed ontology class, numerical readings, units, confidence score, and source citation. In multi-step scientific workflows, an HTAM task-dependency hierarchy enforces prerequisite ordering: data acquisition and unit calibration complete before spatial or ecological processing, and processing completes before synthesis.

### Stage 4: Human-in-the-Loop Epistemic Gating and Signed Provenance (Totem)

No probabilistic candidate enters confirmed memory automatically. A human reviewer inspects the proposed record, checks units and source evidence against domain rules, and records an explicit approval, revision, or rejection. Totem writes the confirmed statement into the DKR as a W3C RDF 1.1 TriG dataset organized into four named graphs: Head, assertion, provenance, and publication info. The compiled Rust `totem` CLI computes a deterministic content hash (Trusty URI) and cryptographic signature over the four graphs. Separating meaning (what the claim asserts), belief (who reviewed and confirmed it, with truth-maintained status), and authority (capability-attenuated permissions defining who may approve or publish) prevents silent state corruption. Basin assessments from UConn CLEAR, Scenario Builder runs, and classroom ground-truth readings are stored in the Totem DKR as separate proposed and confirmed claims, so a modeled basin score, a hypothetical land-cover scenario, and a student measurement each keep their own review history.

### Stage 5: Federated Open Traces and Commercial Demonstration

Confirmed records move cleanly into public or institutional distribution. For open science and education, `totem-atproto` bridges nanopublications with AT Protocol records under strict RFC 3986 validation, enabling portable, verifiable research traces across decentralized networks. For commercial decision-making, ShurIQ applies the same cybernetic governance pattern to brand and market intelligence: automated Scout workflows extract typed signals nightly, InfraNodus builds discourse graphs to measure structural gaps and topical modularity, a rubric registry combines observable inputs with graph-structural metrics, and a daily human ruling panel approves state deltas before confirmed publication.

### Geospatial Intelligence: ARIES Semantic Modeling and the UConn CLEAR Local Watershed Assessment Tool

The geospatial companion extends the closed loop from station readings to the basins that contain the stations. Two bodies of academic and applied work ground this extension: ARIES / k.LAB semantic ecosystem-services modeling, and UConn CLEAR's Local Watershed Assessment Tool (http://s.uconn.edu/wshedtool), the target partner and topic organization for this work.

**ARIES / k.LAB.** ARIES (Artificial Intelligence for Ecosystem Services) and its k.LAB modeling language express a query as "observe concept in context": an observation concept carries its units and its place and time context, and the modeling system assembles a suitable model for that context (Villa et al., 2009; Villa et al., 2014; Capriolo et al., 2020). ARIES assigns source, sink, and flow roles to ecosystem services, and it checks scale alignment across coordinate reference system, resolution, season, and units before layers are combined. The companion already implements a semantic GIS layer registry, bitemporal canopy change detection with cloud and shadow gating, a riparian sediment retention and turbidity attenuation model slot, and a TriG provenance bundle with five named graphs.

**UConn CLEAR Local Watershed Assessment Tool.** CLEAR scores Connecticut local watersheds from 1 m NOAA C-CAP land cover (2016 imagery), simplified to Natural, Impervious, and Ag-like (Lei-Parent and Arnold, 2022). The live basin layer contains 4,363 Connecticut local basins (the webinar reports 4,362), averaging about 786 acres, while 244 modified HUC-12 basins average 21,056 acres. Each local basin is divided into the upland watershed ("pressures from watershed land use") and the 100-foot riparian buffer ("mitigative effects of buffer"). Land-cover weights are Natural 1, Ag-like 2, and Impervious 7. The Watershed Condition Index (WCI) scores the upland, the Buffer Condition Index (BCI) scores the buffer, and the two combine into the Combined Condition Index (CCI), scaled from 0 (poor) to 1 (excellent). CLEAR fitted CCI to the CT DEEP Macroinvertebrate Multi-metric Index (MMI) using 160 samples from 144 sites; the webinar scatter plot reads MMI = 0.6131 x weighted CCI + 0.1972, with R squared = 0.4981. The Nitrogen Enrichment Factor (EF) is the ratio of expected nitrogen load to a theoretical natural load, where 1 means the natural condition, based on USGS gauge data and USGS SPARROW.

**Recovery Categories and strategies.** A basin is Conservation if CCI >= 0.75, Recovery if 0.43 <= CCI < 0.75, and Mitigation if CCI < 0.43. The matching strategies are land conservation and riparian protection; reforesting key areas and riparian restoration; and riparian restoration and urban tree canopy. CLEAR organizes the tool in four stages: Story Map, CCI Dashboard, Scenario Builder, and Strategies. Its partnership model links CLEAR, NEMO municipal outreach, the Long Island Sound Study, CT DEEP, and undergraduate STEM networks such as Stormwater Corps.

**Live schema.** The public ArcGIS services, retrieved on 2026-12-24, are the basin layer (layer "1m_100ft", 119 fields, including `basin_uid`, `major`, `regional`, `subregion`, upland and riparian acres, `wci`, `bci`, `wgt_cci`, `policy`, and `ef`), the town layer (`town`, `cnt_basin`, and basin counts per Recovery Category), and the Scenario Builder geoprocessing task. Scenario Builder takes a point location, a target Recovery Category, and impervious and ag-like change in the upland and in the riparian zone, and returns current, managed, and target Recovery Category, current and managed CCI, deviation from target CCI, and current and managed EF.

**Inferred formulas.** CLEAR does not publish the index equations. The following formulas are inferred and verified by recomputation against all 4,363 published records:

- WCI = N / (N + 2 AL + 7 IC) on upland acres, and BCI uses the same expression on riparian acres (N Natural, AL Ag-like, IC Impervious). Both inferred formulas match the stored values within 0.005.
- Inferred CCI combination: CCI = WCI x (1 - WCI + BCI) when BCI >= WCI, and CCI = WCI - (WCI - BCI) x (1 - WCI) x BCI when BCI < WCI. The inferred CCI falls within 0.01 of the stored CCI for 97.4% of basins and yields the same Recovery Category for 98.8% of basins.
- Inferred EF: EF is approximately exp(2.7642 - 2.7411 x CCI), within 0.010 of the stored EF.
- The stored `policy` value matches the published Recovery Category thresholds for all 4,363 basins.

**Verified basin records.**

| Record | Scope | CCI | Recovery Category | EF | Acres |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 4000-40 | Connecticut Main Stem | 0.64 | Recovery | 2.75 | 1,187.18 |
| 4000-42 | Connecticut Main Stem | 0.59 | Recovery | 3.15 | 448.08 |
| 4000-44 | Connecticut Main Stem | 0.84 | Conservation | 1.59 | 725.23 |

The Norwalk region contains 79 local basins across the Norwalk River, Silvermine River, and Comstock Brook: 1 Conservation, 37 Recovery, and 41 Mitigation. In the town layer, Norwalk has 42 basins (41 Mitigation, 1 Recovery), Wilton has 52 basins (28 Mitigation, 24 Recovery), and Ridgefield has 37 basins (3 Conservation, 23 Recovery, 11 Mitigation).

**Ontology bridge.** The companion maps CLEAR's schema onto established standards:

- **GeoSPARQL:** `major` > `regional` > `subregion` > `basin_uid` forms a `geo:sfWithin` chain, and the upland watershed and the 100-foot riparian zone are zones within the local basin.
- **SOSA/SSN:** land-cover shares, WCI, BCI, CCI, and EF are `sosa:Observation` records on zones or basins; classroom readings of water clarity, temperature, dissolved oxygen, and canopy cover come from Perceptagon sensors; CT DEEP MMI samples are the calibration observations.
- **PROV-O and nanopublications:** basin assessments are `prov:Entity` records derived from index observations and attributed to UConn CLEAR; Scenario Builder runs are `prov:Activity` records kept separate from current state; reviewer confirmations are signed nanopublication assertions recorded by Totem in the user's DKR.
- **ARIES:** the upland watershed takes the pressure source role, the 100-foot riparian buffer takes the buffer sink role, and CCI and EF summarize the ecosystem-service flow.

## 4. Verified Empirical and Implementation Evidence

Current software builds verify the core primitives and end-to-end workflows:

- **Compiled Rust Provenance Kernel (`totem-rs`):** The workspace builds a standalone 1.19 MB `totem` binary across four crates: `totem-trig` (15 unit tests verifying W3C RDF 1.1 TriG parsing, serialization, and sorted N-Quads round-trips), `totem-nanopub` (6 tests verifying Trusty URI generation, RSA signing, verification, and one-byte tamper rejection), `totem-atproto` (19 tests verifying bidirectional AT-URI and nanopublication bridging under RFC 3986 constraints), and `totem-cli` (5 tests verifying JSON stdin/stdout execution). All 45 workspace tests, formatting checks, and clippy lints pass.
- **FAIRStation Signer Parity and Tamper Resistance:** Integration testing of FAIRStation with `FAIRSTATION_SIGNER=rust` passes all 84 test runs (458 assertions, 0 failures, 1 skip) invoking the compiled `totem` binary directly with zero fallback. Signing the synthetic watershed cohort fixture transforms 26 unsigned quads (Head: 4, assertion: 9, provenance: 9, publication info: 4) into 30 signed quads by appending 4 signature quads with 0 dropped triples, producing identical Trusty URIs across Rust and Python signers under shared keys and rejecting single-byte tampering. On stormwater ATProto bridge fixtures, projection and signing expand 30 quads to 38 and 42 signed quads with verified Trusty URI parity.
- **Educational Curriculum Grounding (Creek Stream-Science Series):** The workflow is documented and demonstrated through applied watershed lessons (synthetic samples WS-001 and WS-101 at site MC-01) and an EarthAgent HTAM classroom lesson showing students how layered dependency locks prevent uncalibrated water-quality analysis.
- **Commercial Intelligence Operations (ShurIQ):** Production workflows operate over canonical five-dimension vertical rubrics combining observable market inputs and InfraNodus discourse-graph structural metrics, pairing nightly automated signal extraction with morning human ruling-panel approval before confirmed state updates.
- **UConn CLEAR Basin Layer:** The live CLEAR basin layer exposes 4,363 Connecticut local basins with WCI, BCI, CCI, Recovery Category, and EF; all stored Recovery Categories match the published thresholds.
- **GIS Inspector:** The GIS inspector (https://aries-gis-demo-v1.shuriq-concept-space.pages.dev/) shows 82 verified basins (Connecticut Main Stem 4000-40 to 4000-49 and 79 Norwalk region basins), a browser scenario builder, the CLEAR strategies, and the schema and ontology map. It is a noindex preview.
- **Companion Writeup:** The companion writeup (https://aries-gis-app-v1.shuriq-concept-space.pages.dev/) documents the CLEAR four-stage workflow, the verified basin table, and the ontology design. It is a noindex preview.

## 5. Open Research Agenda

Future empirical evaluation targets four open problems:

1. **Formal Verification of Epistemic Transitions:** Integrating Eclipse Biscuit capability attenuation and Cedar authorization policies directly into the `totem-rs` write path so that every belief-state transition carries machine-checkable authority proofs.
2. **Structural Evaluation of Agent Plans:** Applying GeoPlan-bench's Weighted Structural Edit Distance (modified Levenshtein distance between planned and ground-truth task DAGs weighted by node centrality) to both classroom watershed workflows and commercial Scout research pipelines.
3. **Longitudinal Human-Review Calibration:** Measuring how explicit provenance inspection and second-order rule histories affect reviewer accuracy, student scientific reasoning, and analyst trust over repeated cycles.
4. **Geospatial Ground-Truth Calibration:** Test whether signed classroom observations of water clarity, dissolved oxygen, temperature, and canopy cover, recorded through Perceptagon sensors and confirmed in the Totem DKR, improve or update CLEAR's CCI-based Recovery Category for the local basins that contain the stations, and whether ARIES source, sink, and flow models reproduce CLEAR's WCI, BCI, and CCI on the same 1 m land cover.

## References

- Capriolo, A., Boschetto, R. G., Mascolo, R. A., Balbi, S., and Villa, F. (2020). Biophysical and economic assessment of four ecosystem services for natural capital accounting in Italy. *Ecosystem Services*, 46, 101207.
- Kuhn, T., Chichester, C., Krauthammer, M., Queralt-Rosinach, N., Verborgh, R., Giannakopoulos, G., Ngonga Ngomo, A.-C., Viglianti, R., and Dumontier, M. (2016). Decentralized provenance-aware publishing with nanopublications. *PeerJ Computer Science*, 2, e78.
- Lei-Parent, Q., and Arnold, C. (2022). An online tool to assess the health of local watersheds. UConn CLEAR Webinar Series.
- Li, K., Wang, J., Wang, Z., Qiao, H., Zhang, W., Meng, D., and Cao, X. (2025). Designing Domain-Specific Agents via Hierarchical Task Abstraction Mechanism. *arXiv preprint arXiv:2511.17198*. https://arxiv.org/abs/2511.17198
- Liang, S., Zhang, Y., and Guo, Y. (2025). PersonaAgent with GraphRAG: Community-Aware Knowledge Graphs for Personalized LLM. *arXiv preprint arXiv:2511.17467*. https://arxiv.org/abs/2511.17467
- Open Geospatial Consortium. (2012). *OGC GeoSPARQL: A Geographic Query Language for RDF Data*.
- Pask, G. (1975). *Conversation, Cognition and Learning: A Cybernetic Theory and Methodology*. Elsevier.
- Villa, F., Ceroni, M., Bagstad, K., Johnson, G., and Krivov, S. (2009). ARIES (Artificial Intelligence for Ecosystem Services): a new tool for ecosystem services assessment, planning, and valuation. BioEcon conference paper. (Title and venue not confirmed in Crossref; verify before submission.)
- Villa, F., et al. (2014). A methodology for adaptable and robust ecosystem services assessment. *PLOS ONE*, 9(3), e91001.
- World Wide Web Consortium. (2013). *PROV-O: The PROV Ontology*. W3C Recommendation.
- World Wide Web Consortium (W3C). (2014). *RDF 1.1 TriG: RDF Dataset Language*. W3C Recommendation. https://www.w3.org/TR/trig/
- Zeng, Q., Fan, B., Chen, Z., Ren, S., Zhou, Z., Zhang, X., Zhen, Y., Xu, F., Li, Y., and Liu, T.-Y. (2025). MirrorMind: Empowering OmniScientist with the Expert Perspectives and Collective Knowledge of Human Scientists. *arXiv preprint arXiv:2511.16997*. https://arxiv.org/abs/2511.16997
- World Wide Web Consortium. (2017). *Semantic Sensor Network Ontology* and *SOSA*. W3C Recommendation.
