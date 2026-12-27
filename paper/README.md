# Cybernetic AI through Dual-Ended Graph Governance

Verified Provenance, Stratified Execution, and Closed-Loop Deployment in Totem, DKR, Perceptagon, and ShurIQ. Version 6, dated December 26, 2026 (document CAI-PAPER-06). Author: Jonny Dubowsky, Sense Collective.

## What the paper covers

A class of students stands at a local stream. They measure water clarity, temperature, dissolved oxygen, and canopy cover with field sensors, and a reviewer confirms each record on school hardware before it is published. An AI system that assists this work needs auditable memory, procedures that cannot be skipped, and a person who approves each result. The paper describes cybernetic AI as a closed loop that keeps a language model inside deterministic controls:

1. **Sensing.** Perceptagon, the physical sensing and actuation hardware framework, records observations from field sensors.
2. **Memory.** Each user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and all of their knowledge graphs outside model weights.
3. **Bounded model output.** Schema checks and a stratified task hierarchy constrain what a model proposes.
4. **Human review and provenance.** A reviewer approves, revises, or rejects each proposal. Totem, the software provenance layer, records the confirmed statement as a signed W3C RDF 1.1 TriG nanopublication in the user's DKR.
5. **Distribution.** Confirmed records move to public or institutional distribution, including ATProto records.

Section 4 describes the general operation of the Perceptagon sensing platform and pairs each operation with established practice in open environmental sensing, volunteer monitoring, and agency calibration. A geospatial layer (Section 5) adds ARIES / k.LAB semantic ecosystem-services modeling and UConn CLEAR basin condition scores around the station observations.

## Worked example and data status

The worked example is the Norwalk River Valley Trail (NRVT). The paper reports the published UConn CLEAR basin record for the local basin at each of 18 trail access points: 12 access points lie in Mitigation basins and 6 lie in Recovery basins, across 14 distinct basins. All basin values are real public CLEAR records retrieved on 2026-12-24.

Until classroom readings are available, the station layer uses real published sensor data from the U.S. Geological Survey continuous water-quality monitor at trail access point 02, retrieved on 2026-12-26. Classroom readings of water clarity, temperature, dissolved oxygen, and canopy cover will replace them as the station layer when the course and workshops produce reviewed records. A separate practice file, `synthetic-creek-practice`, supports exercises and is kept apart from published readings.

## Read it

| Edition | Link |
| --- | --- |
| Full text in this repository | [thesis.md](thesis.md) |
| Web edition of the full paper (HTML) | [cybernetic-ai-thesis.html](cybernetic-ai-thesis.html) |
| Abstract | [abstract.md](abstract.md) |
| Print-ready PDF (Letter size, 19 pages) | [cybernetic-ai-thesis.pdf](cybernetic-ai-thesis.pdf) |
| Plain-language introduction, "Why a stream reading needs a map" | [why-a-stream-reading-needs-a-map.html](why-a-stream-reading-needs-a-map.html) |
| Research poster (HTML, companion to CAI-PAPER-06) | [cybernetic-ai-poster-v6.html](cybernetic-ai-poster-v6.html) |
| Research poster PDF (2 pages, CAI-POSTER-02) | [cybernetic-ai-research-poster.pdf](cybernetic-ai-research-poster.pdf) |
| Interactive research poster | https://cybernetic-ai-poster.apps.grok.bot |
| Web reading edition | https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/ |
| NRVT Watershed Atlas | https://nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev/ |

## Contents

| File | Contents |
| --- | --- |
| `thesis.md` | Full paper: introduction, background, five-stage architecture, Perceptagon sensing platform, geospatial layer with the NRVT worked example, implementation evidence, limitations and data status, open research agenda, references |
| `cybernetic-ai-thesis.html` | The full paper as a self-contained web page, with figures, tables, and equations |
| `abstract.md` | Abstract and keywords |
| `cybernetic-ai-thesis.pdf` | The full paper, typeset for print (19 pages) |
| `why-a-stream-reading-needs-a-map.html` | Plain-language introduction to stream readings and basin condition, for first-time readers |
| `cybernetic-ai-poster-v6.html` | The research poster as a self-contained HTML page |
| `cybernetic-ai-research-poster.pdf` | The 2-page research poster (CAI-POSTER-02): the summary plate and the closed-loop plate |
| `figures/` | Figures as SVG, PNG, and JPEG: task hierarchy, closed loop, orbit to the stream bed, Perceptagon hardware, Perceptagon feedback loop, ground truth stack, canopy cutaway, statewide CLEAR basins, basin condition, NRVT CCI profile |
| `CITATION.cff` | Citation metadata in Citation File Format |
| `citation.bib` | BibTeX entry |

## Evidence in this repository

| Paper section | Related files |
| --- | --- |
| Section 3.4 and Section 6: signed provenance | [`schemas/totem-claim-template.trig`](../schemas/totem-claim-template.trig) |
| Section 3.5: ATProto and nanopublication bridge | [`rfcs/002-atproto-nanopub-citations.md`](../rfcs/002-atproto-nanopub-citations.md) |
| Section 6: curriculum grounding | [`curriculum/lesson-plan.md`](../curriculum/lesson-plan.md), [`curriculum/workflows.md`](../curriculum/workflows.md) |
| Section 5: UConn CLEAR ontology bridge and basin records | [`schemas/uconn-clear-totem-ontology.ttl`](../schemas/uconn-clear-totem-ontology.ttl), [`examples/creek-clear-classroom.db`](../examples/creek-clear-classroom.db), [`companions/aries-gis-companion/`](../companions/aries-gis-companion/) |
| Dataset verification | [`examples/verify-pds-blobs.sh`](../examples/verify-pds-blobs.sh) |

## Discuss

Critique, citations, and open questions go in the paper thread in [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions). [DISCUSSIONS.md](../DISCUSSIONS.md), Thread 3, lists starter questions. Errors and missing citations can also be reported with the [Paper comment](../.github/ISSUE_TEMPLATE/paper-comment.md) issue template.

## Acknowledgments

Contributions by David Muller of Sense Collective.

Discover AI is a source that helped bring these ideas together. Part 1 of its series, "AI Dual Manifold Cognitive Architecture (Experts only)" (https://www.youtube.com/watch?v=8GGuKOrooJA, 27 November 2025), covers MirrorMind and PersonaAgent with GraphRAG. The members-only Part 2 covers EarthAgent, HTAM, and the Cybernetic AI synthesis.

## Cite

See [CITATION.cff](CITATION.cff) or [citation.bib](citation.bib).

## License

The repository code is MIT licensed. See [LICENSE](../LICENSE).
