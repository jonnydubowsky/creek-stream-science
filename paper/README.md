# Cybernetic AI through Dual-Ended Graph Governance

Research synthesis of Totem, Dynamic Knowledge Repositories, Perceptagon, and ShurIQ. Version dated December 24, 2026.

## What the paper covers

Large language model agents can run analysis on uncalibrated data, fabricate citations, or change shared state without an audit trail. The paper describes cybernetic AI as a closed loop that keeps a language model inside deterministic controls:

1. **Sensing.** Perceptagon, the physical hardware framework, records observations from field sensors.
2. **Memory.** The user's Dynamic Knowledge Repository (DKR) holds their Totem Persona data and knowledge graphs outside model weights.
3. **Bounded model output.** Schema checks and a stratified task hierarchy constrain what a model proposes.
4. **Human review and provenance.** A reviewer approves, revises or rejects each proposal. Totem, the provenance layer inside the DKR, records the confirmed statement as a signed W3C RDF 1.1 TriG Nanopublication.
5. **Distribution.** Confirmed records move to public or institutional distribution, including ATProto records.

A geospatial layer adds ARIES / k.LAB semantic ecosystem-services modeling and UConn CLEAR basin condition scores around the station observations.

The running example is watershed-monitoring fieldwork: students log water clarity, temperature, dissolved oxygen and canopy cover at stations along local streams with Perceptagon sensors, and reviewers confirm the records in Totem. Creek is the open watershed curriculum and public dataset for that loop. Classroom station readings in the examples are synthetic. UConn CLEAR basin values are real public records.

## Read it

| Edition | Link |
| --- | --- |
| Full text in this repository | [thesis.md](thesis.md) |
| Abstract | [abstract.md](abstract.md) |
| Print-ready PDF (Letter size) | [cybernetic-ai-thesis.pdf](cybernetic-ai-thesis.pdf) |
| Web reading edition | https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/ |
| Interactive poster | https://cybernetic-ai-poster.apps.grok.bot |

## Contents

| File | Contents |
| --- | --- |
| `thesis.md` | Full synthesis: problem statement, capability matrix, five-stage architecture, geospatial intelligence, verified evidence, open research agenda, references |
| `abstract.md` | Abstract and keywords |
| `cybernetic-ai-thesis.pdf` | Abstract followed by the full synthesis, set for print |
| `CITATION.cff` | Citation metadata in Citation File Format |
| `citation.bib` | BibTeX entry |

## Evidence in this repository

| Paper section | Related files |
| --- | --- |
| Stage 4 and Section 4: signed provenance | [`schemas/totem-claim-template.trig`](../schemas/totem-claim-template.trig) |
| Stage 5: ATProto and Nanopublication bridge | [`rfcs/002-atproto-nanopub-citations.md`](../rfcs/002-atproto-nanopub-citations.md) |
| Section 4: educational curriculum grounding | [`curriculum/lesson-plan.md`](../curriculum/lesson-plan.md), [`curriculum/workflows.md`](../curriculum/workflows.md) |
| Geospatial intelligence: UConn CLEAR ontology bridge | [`schemas/uconn-clear-totem-ontology.ttl`](../schemas/uconn-clear-totem-ontology.ttl), [`companions/aries-gis-companion/`](../companions/aries-gis-companion/) |
| Section 4: dataset verification | [`examples/verify-pds-blobs.sh`](../examples/verify-pds-blobs.sh) |

## Discuss

Critique, citations and open questions go in the paper thread in [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions). [DISCUSSIONS.md](../DISCUSSIONS.md), Thread 3, lists starter questions. Errors and missing citations can also be reported with the [Paper comment](../.github/ISSUE_TEMPLATE/paper-comment.md) issue template.

## Cite

See [CITATION.cff](CITATION.cff) or [citation.bib](citation.bib).

## License

The repository code is MIT licensed. See [LICENSE](../LICENSE).
