# NotebookLM slide decks

Nine unique Gemini NotebookLM slide decks on Cybernetic AI, Totem, Perceptagon, and the geospatial layer, plus slide catalogs and an interactive basin-assessment explainer. The PDFs are image-only landscape slides (1344 x 756 pt). They sit beside the research paper in [`paper/`](../paper/) and the ARIES-inspired GIS companion in [`companions/aries-gis-companion/`](../companions/aries-gis-companion/).

Open a PDF for the full deck. Open a catalog for a slide-by-slide index. Open the geospatial explainer in a browser for the clickable two-layer diagram.

## Decks

| Date | Title | Pages | Size | PDF | Catalog |
| --- | --- | --- | --- | --- | --- |
| 2026-12-24 | Cybernetic AI Blueprint | 17 | 19.3 MB | [pdf](pdfs/2026-12-24-cybernetic-ai-blueprint-17p.pdf) | none yet |
| 2026-12-24 | Totem Protocol v0.1 | 18 | 17.6 MB | [pdf](pdfs/2026-12-24-totem-protocol-v0.1-18p.pdf) | none yet |
| 2026-12-25 | Project Diagrams (geospatial layer) | 11 | 12.5 MB | [pdf](pdfs/2026-12-25-project-diagrams.pdf) | [catalog](catalogs/2026-12-25-project-diagrams-pages-catalog.md) |
| 2026-12-26 | The Bitter Lesson at the Stream | 13 | 14.7 MB | [pdf](pdfs/2026-12-26-bitter-lesson-stream-deck.pdf) | [catalog](catalogs/2026-12-26-bitter-lesson-stream-deck-pages-catalog.md) |
| 2026-12-26 | Cybernetic AI: Dual-Ended Graph Governance | 10 | 11.4 MB | [pdf](pdfs/2026-12-26-dual-ended-graph-governance.pdf) | [catalog](catalogs/2026-12-26-dual-ended-graph-governance-pages-catalog.md) |
| 2026-12-26 | Bounding Probabilistic Generation with Dual-Ended Graph Governance | 10 | 10.6 MB | [pdf](pdfs/2026-12-26-five-stage-closed-loop.pdf) | [catalog](catalogs/2026-12-26-five-stage-closed-loop-pages-catalog.md) |
| 2026-12-26 | Cybernetic AI: Implementation Evidence | 8 | 8.7 MB | [pdf](pdfs/2026-12-26-implementation-evidence.pdf) | [catalog](catalogs/2026-12-26-implementation-evidence-pages-catalog.md) |
| 2026-12-26 | The Open Research Agenda for Cybernetic AI | 8 | 9.0 MB | [pdf](pdfs/2026-12-26-open-research-agenda.pdf) | [catalog](catalogs/2026-12-26-open-research-agenda-pages-catalog.md) |
| 2026-12-26 | Turning AI Architecture Claims Into Verifiable Ground-Truth Evidence | 15 | 15.6 MB | [pdf](pdfs/2026-12-26-turning-ai-architecture-claims-into-evidence.pdf) | none yet |

## What each deck covers

**Cybernetic AI Blueprint** (17 pages). Overview of the Cybernetic AI stack: Perceptagon sensing, Totem provenance and the DKR, the open watershed curriculum, and the ShurIQ commercial demonstration. Companion to the architecture section of the paper.

**Totem Protocol v0.1** (18 pages). The Totem provenance protocol, including the split of meaning (what a claim asserts), belief (who reviewed it), and authority (who may approve or publish it) in signed nanopublications.

**Project Diagrams** (11 pages). The geospatial layer. Perceptagon readings and Totem records are grounded in basin geography through ARIES semantic modeling and the UConn CLEAR local watershed assessment. Covers CLEAR indices and recovery tiers, the Norwalk River Valley Trail as field transect, the ontology map to GeoSPARQL, SOSA/SSN, and PROV-O, and the three-plane closed loop.

**The Bitter Lesson at the Stream** (13 pages). Why watershed work cannot trade compute for physical reality. Statewide CLEAR mapping, the hidden half under the canopy, the simulation trap, and the Perceptagon plus Totem ground-truth stack. Best used as a companion to the paper and the geospatial figures, not as a replacement for them.

**Cybernetic AI: Dual-Ended Graph Governance** (10 pages). Architectural explainer, Section 1 of a longer sequence. Failure modes of unconstrained agents, the retraining bottleneck, the LLM as a bounded semantic transformation operator, graph repair instead of weight changes, dual-ended governance (MirrorMind and PersonaAgent expanding state space, EarthAgent constricting action space), the five-stage loop, and four architectural contributions.

**Bounding Probabilistic Generation with Dual-Ended Graph Governance** (10 pages). Walks the five-stage closed loop: sensing and second-order hardware, externalized DKR memory, schema-checked HTAM execution, human epistemic gating with signed provenance, and federated open traces plus commercial demonstration. Adds the tripartite split of meaning, belief, and authority, the geospatial layer where context precedes observation, and a six-layer standards matrix.

**Cybernetic AI: Implementation Evidence** (8 pages). Engineering-audit view of the same architecture: totem-rs (45/45 tests) and FAIRStation (84 runs, 458 assertions), Rust/Python signer parity, HTAM curriculum dependency locks, the ShurIQ closed-loop commercial workflow, and geospatial verification against 4,363 UConn CLEAR basins.

**The Open Research Agenda for Cybernetic AI** (8 pages). Four research pillars by Jonny Dubowsky and David Muller (Sense Collective): formal verification of epistemic transitions, structural evaluation of agent plans, longitudinal human-review calibration, and geospatial ground-truth calibration. Closes with a research vector matrix and a call for accountable AI.

**Turning AI Architecture Claims Into Verifiable Ground-Truth Evidence** (15 pages). Turns architecture claims into checkable evidence: automated tests, signed provenance, basin records, and the closed review loop, so statements about the stack can be verified rather than asserted.

## Geospatial interactive explainer

[Open the explainer](geospatial-interactive/geospatial-interactive-source.html) in a local browser (GitHub will not run the page). It is a clickable companion to the project-diagrams deck and to Section 5 of the paper.

A two-layer diagram (semantic graph above terrain and basin hydrology) has sixteen numbered markers. Selecting a marker or a row in the index opens a card with UConn CLEAR basin figures and published USGS sensor readings. The worked example is the Norwalk River Valley Trail. Basin values are CLEAR records retrieved on 2026-12-24. Sensor values are provisional USGS readings retrieved on 2026-12-26.

| File | Role |
| --- | --- |
| [geospatial-interactive-source.html](geospatial-interactive/geospatial-interactive-source.html) | Interactive explainer |
| [geospatial-layer-basin-assessment.jpg](geospatial-interactive/geospatial-layer-basin-assessment.jpg) | Diagram used by the explainer |

## Layout

| Path | Contents |
| --- | --- |
| [pdfs/](pdfs/) | Nine unique NotebookLM PDFs |
| [catalogs/](catalogs/) | Slide-by-slide catalogs for six of the nine decks |
| [geospatial-interactive/](geospatial-interactive/) | Interactive geospatial explainer and its diagram |

## Notes

- The catalogs describe how each slide was rendered and checked. Paths inside them that start with `/workspace/synthesis-illustrations/` are from the original staging workspace, not this repository. Use the PDF links in the table above.
- Three decks (the 24 December blueprint, Totem Protocol v0.1, and the 15-page evidence deck) do not yet have catalogs.
- These files are large (about 120 MB of PDFs). Clone with `--filter=blob:none` if you only need the paper and schemas.
