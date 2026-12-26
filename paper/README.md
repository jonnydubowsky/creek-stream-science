# Cybernetic AI through Dual-Ended Graph Governance

Verified Provenance, Stratified Execution, and Closed-Loop Deployment in Totem, DKR, Perceptagon, and ShurIQ. Version 5, dated December 26, 2026 (document CAI-PAPER-05). Author: Jonny Dubowsky, Sense Collective (jonny@sensecollective.org).

## What the paper covers

Students measure water clarity, temperature, dissolved oxygen, and canopy cover at local streams, and a reviewer confirms each record before it is published. An AI system that assists this work needs auditable memory, procedures that cannot be skipped, and accountable human oversight. Large language model agents can run analysis on uncalibrated data, fabricate citations, or change shared state without an audit trail. The paper describes cybernetic AI as a closed loop that keeps a language model inside deterministic controls:

1. **Sensing.** Perceptagon, the physical hardware framework, records observations from field sensors. Section 4 of the paper describes its general operation: Arduino code libraries on sensor nodes, application integration on Raspberry Pi and other single-board computers, publish and subscribe transport of readings, and calibration, including remote calibration with field researchers and government agencies.
2. **Memory.** The user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and knowledge graphs outside model weights.
3. **Bounded model output.** Schema checks and a stratified task hierarchy constrain what a model proposes.
4. **Human review and provenance.** A reviewer approves, revises, or rejects each proposal. Totem, the provenance layer inside the DKR, records the confirmed statement as a signed W3C RDF 1.1 TriG nanopublication.
5. **Distribution.** Confirmed records move to public or institutional distribution, including ATProto records.

A geospatial layer adds ARIES / k.LAB semantic ecosystem-services modeling and UConn CLEAR basin condition scores around the station observations.

## Worked example and data status

The worked example is the Norwalk River Valley Trail (NRVT). The paper reports the published UConn CLEAR basin record for the local basin at each of 18 trail access points: 12 access points lie in Mitigation basins and 6 lie in Recovery basins, across 14 distinct basins. All basin values are real public CLEAR records retrieved on 2026-12-24.

Until classroom readings are available, the station layer uses real published sensor data: the U.S. Geological Survey continuous water-quality monitor at the Maritime Aquarium (station 410606073245700), which is trail access point 02. Section 5.5 of the paper tabulates its published values for 2026-12-26, and [`examples/usgs-published-sensor-readings.csv`](../examples/usgs-published-sensor-readings.csv) holds the same readings. Classroom readings will replace them as the station layer when the course and workshops produce reviewed records. The practice files elsewhere in this repository are kept apart from published readings.

## Read it

| Edition | Link |
| --- | --- |
| Full text in this repository | [thesis.md](thesis.md) |
| Abstract | [abstract.md](abstract.md) |
| Print-ready PDF (Letter size, 16 pages) | [cybernetic-ai-thesis.pdf](cybernetic-ai-thesis.pdf) |
| Paper as standalone HTML | [cybernetic-ai-paper.html](cybernetic-ai-paper.html) |
| Academic poster as standalone HTML (48 x 36 in) | [cybernetic-ai-poster.html](cybernetic-ai-poster.html) |
| Research poster PDF (2 pages, CAI-POSTER-02) | [cybernetic-ai-research-poster.pdf](cybernetic-ai-research-poster.pdf) |
| Interactive research poster | https://cybernetic-ai-poster.apps.grok.bot |
| Web reading edition | https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/ |
| NRVT Watershed Atlas | https://nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev/ |

## Contents

| File | Contents |
| --- | --- |
| `thesis.md` | Full paper: introduction, background, five-stage architecture, the Perceptagon sensing platform and related practice, geospatial layer with the NRVT worked example and published sensor readings, implementation evidence, limitations and data status, open research agenda, references |
| `abstract.md` | Abstract and keywords |
| `cybernetic-ai-thesis.pdf` | The full paper, typeset for print |
| `cybernetic-ai-research-poster.pdf` | The 2-page research poster (CAI-POSTER-02): the summary plate and the closed-loop plate |
| `cybernetic-ai-paper.html`, `cybernetic-ai-poster.html` | Standalone HTML editions of the paper and the academic poster |
| `figures/` | The five figures: task hierarchy, closed loop, Perceptagon feedback loop, basin condition, NRVT CCI profile |
| `CITATION.cff` | Citation metadata in Citation File Format |
| `citation.bib` | BibTeX entry |

## Evidence in this repository

| Paper section | Related files |
| --- | --- |
| Section 3.4 and Section 6: signed provenance | [`schemas/totem-claim-template.trig`](../schemas/totem-claim-template.trig) |
| Section 3.5: ATProto and nanopublication bridge | [`rfcs/002-atproto-nanopub-citations.md`](../rfcs/002-atproto-nanopub-citations.md) |
| Section 6: curriculum grounding | [`curriculum/lesson-plan.md`](../curriculum/lesson-plan.md), [`curriculum/workflows.md`](../curriculum/workflows.md) |
| Section 5: UConn CLEAR ontology bridge and basin records | [`schemas/uconn-clear-totem-ontology.ttl`](../schemas/uconn-clear-totem-ontology.ttl), [`examples/creek-clear-classroom.db`](../examples/creek-clear-classroom.db), [`companions/aries-gis-companion/`](../companions/aries-gis-companion/) |
| Section 5.5: published sensor readings | [`examples/usgs-published-sensor-readings.csv`](../examples/usgs-published-sensor-readings.csv) |
| Dataset verification | [`examples/verify-pds-blobs.sh`](../examples/verify-pds-blobs.sh) |

## Discuss

Critique, citations, and open questions go in the paper thread in [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions). [DISCUSSIONS.md](../DISCUSSIONS.md), Thread 3, lists starter questions. Errors and missing citations can also be reported with the [Paper comment](../.github/ISSUE_TEMPLATE/paper-comment.md) issue template.

## Acknowledgments

Contributions by David Muller of Sense Collective.

Discover AI (https://www.youtube.com/@code4ai) is a source that helped synthesize these ideas together. Part 1, "AI Dual Manifold Cognitive Architecture (Experts only)" (https://www.youtube.com/watch?v=8GGuKOrooJA, 27 November 2025), covers MirrorMind (arXiv:2511.16997) and PersonaAgent with GraphRAG (arXiv:2511.17467). The channel's members-only Part 2 covers EarthAgent / HTAM (arXiv:2511.17198) and the Cybernetic AI synthesis.

## Cite

See [CITATION.cff](CITATION.cff) or [citation.bib](citation.bib).

## License

The repository code is MIT licensed. See [LICENSE](../LICENSE).
