# Stream Science: Open Watershed-Monitoring Curriculum and Public Stream Dataset

In watershed-monitoring fieldwork, students log water clarity, temperature, dissolved oxygen and canopy cover at stations along local streams with Perceptagon sensors, then check the records on school hardware. The open watershed-monitoring curriculum and public stream dataset in this repository document that monitoring loop.

Two project names appear throughout this repository:

- **Perceptagon** is the hardware framework: the physical field sensors and monitoring stations.
- **Totem** is the software provenance and knowledge layer. It records what each statement claims and who confirmed it, inside a user's Dynamic Knowledge Repository (DKR), which holds their Totem Persona data and all their knowledge graphs.

This repository is the public home for the schemas, proposals (RFCs), curriculum files, verification scripts and the Cybernetic AI research paper behind that loop. Classes can share reviewed creek data as SQLite files on ATProto (the protocol behind Bluesky), list them on [dbshare.town](https://dbshare.town), open them in Datasette Lite, and cite them from signed Nanopublications (small signed claims with provenance). [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) is the place for longer questions, replications and critiques.

## Start here

| If you want to... | Open first | Then |
| --- | --- | --- |
| 1. Explore the live data in 30 seconds | [Norwalk River Valley Trail database on dbshare.town](https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail) (real public data) | [Datasette Lite view of the same file](https://lite.datasette.io/?url=https%3A%2F%2Fconocybe.us-west.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%3Aplc%3A2mlywtegte2pnyhk6bz4j643%26cid%3Dbafkreihlozidi2t6aiq7odosyswklrkf74rreb4zyt4cc3ze627v2mxorq&name=%2Fnorwalk-river-valley-trail.db), [NRVT watershed atlas](https://nrvt-watershed-atlas-v1.shuriq-concept-space.pages.dev/) |
| 2. Try the curriculum and lab | [Four-unit watershed lesson plan](curriculum/lesson-plan.md) | [Stream Science Lab](https://stream-science-lab-v1.shuriq-concept-space.pages.dev/), [lesson plan web edition](https://creek-lesson-plan-v1.shuriq-concept-space.pages.dev/), [ARIES geospatial companion](companions/aries-gis-companion/) |
| 3. Read the research paper and interactive poster | [paper/thesis.md](paper/thesis.md) | [Web reading edition](https://cybernetic-ai-paper-v1.shuriq-concept-space.pages.dev/), [interactive poster](https://cybernetic-ai-poster.apps.grok.bot), [poster PDF](paper/cybernetic-ai-research-poster.pdf), [print PDF](paper/cybernetic-ai-thesis.pdf) |
| 4. Dig into the architecture and tools | [Totem and Perceptagon introduction](https://totem-perceptagon-intro-v1.shuriq-concept-space.pages.dev/) | [RFC 002: citing ATProto records](rfcs/002-atproto-nanopub-citations.md), [SQLite extensions demo](https://sqlite-ecosystem-creek-v1.shuriq-concept-space.pages.dev/), [open-weights models for schools](https://school-open-weights-v1.shuriq-concept-space.pages.dev/) |

## Real public data and synthetic example readings

The datasets in this project come from two kinds of source. Keep them apart when citing or reusing a number. Until classroom readings are available, the station layer of the research paper uses real published sensor data from the U.S. Geological Survey. The synthetic files below are practice material.

| Dataset | Where | Data kind | Contents |
| --- | --- | --- | --- |
| `norwalk-river-valley-trail` | [dbshare.town](https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail) | Real public data | 79 UConn CLEAR local basins, CLEAR town summaries, 18 trail access points and 30 OpenStreetMap trail segments, USGS 01209700 daily discharge, Water Quality Portal results |
| `creek-sqlite-extensions` | [dbshare.town](https://dbshare.town/@jonnydubowsky.bsky.social/creek-sqlite-extensions) | Mixed | 79 real UConn CLEAR basins in the Norwalk regional basin, plus 104 synthetic classroom stream observations |
| `creek-reviewed` | [dbshare.town](https://dbshare.town/@jonnydubowsky.bsky.social/creek-reviewed) | Synthetic examples | Station MC-01, 8 readings, 8 review decisions (6 confirmed, 2 rejected), 8 SHA-256 receipts |
| `synthetic-creek-practice` | [dbshare.town](https://dbshare.town/@jonnydubowsky.bsky.social/synthetic-creek-practice) | Synthetic examples | 3 sites, 6 sample runs, 24 sensor readings, 7 practice queries |
| `examples/usgs-published-sensor-readings.csv` | This repository | Real published sensor data | Provisional instantaneous values from the USGS continuous water-quality monitor at the Maritime Aquarium (station 410606073245700, trail access point 02) on 2026-12-26, and discharge and gage height at South Wilton (station 01209700) on 2026-10-19 |
| `examples/creek-clear-classroom.db` | This repository | Mixed | 82 real CLEAR basins and 6 towns, joined with synthetic classroom readings at MC-01 |

All five published and bundled datasets are CC0 1.0.

## Discussions

Four starter threads give each group of readers a place to reply. [DISCUSSIONS.md](DISCUSSIONS.md) holds the full text of each starter.

| Thread | Category | For |
| --- | --- | --- |
| Watershed data and local replication | Show and tell | Anyone bringing another river or watershed into the CLEAR, USGS and Water Quality Portal SQLite and Datasette Lite format |
| ATProto and Nanopublications provenance | Ideas | The RFC 3986 citation bridge, signed claims, and citing a dbshare.town file by its blob CID |
| Cybernetic AI paper and closed-loop review | General | Critique, citations and open questions on the paper and the interactive poster |
| Curriculum, fieldwork and open-weights school hardware | Q&A | Teachers, students and people setting up local models on school hardware |

Comment on any RFC in Discussions and name the RFC and question number, for example "RFC 001, question 2". Issues can also be opened with one of the [issue templates](.github/ISSUE_TEMPLATE/). [CONTRIBUTING.md](CONTRIBUTING.md) explains how to take part.

## Research paper

[paper/](paper/) holds the research synthesis *Cybernetic AI through Dual-Ended Graph Governance: Verified Provenance, Stratified Execution, and Closed-Loop Deployment in Totem, DKR, Perceptagon, and ShurIQ*, Version 6, by Jonny Dubowsky of Sense Collective, with its abstract, a print-ready PDF, the 2-page research poster ([paper/cybernetic-ai-research-poster.pdf](paper/cybernetic-ai-research-poster.pdf)), four figures, and citation files. The paper explains how Perceptagon sensing, the DKR, schema-checked model output, human review recorded by Totem, and public distribution fit together as one closed loop, with ARIES / k.LAB and UConn CLEAR basin scores as the geospatial layer.

## Opening RFCs

| RFC | Topic | Status |
| --- | --- | --- |
| [001](rfcs/001-school-namespaces-and-spaces.md) | School accounts, namespaces, dataset slugs and three ATProto Spaces tiers | Draft, open for comment |
| [002](rfcs/002-atproto-nanopub-citations.md) | Citing ATProto records from signed Nanopublications with an RFC 3986 safe profile | Draft, open for comment |
| [003](rfcs/003-site-records-and-privacy-masking.md) | Site records, station IDs, calibration logs, seasonal baselines and coordinate privacy | Draft, open for comment |

## Repository layout

| Path | Contents |
| --- | --- |
| [paper/](paper/) | Cybernetic AI research synthesis, Version 2: thesis, abstract, print PDF, research poster PDF, figures, CITATION.cff and BibTeX |
| [curriculum/](curriculum/) | Four-unit lesson plan, four data workflows, and a worked JSON-LD and TriG bundle for station MC-01 |
| [rfcs/](rfcs/) | Opening proposals for namespaces, citations and site records |
| [schemas/](schemas/) | SQLite table definitions, the `town.dbshare.database` record example, the Totem TriG claim template, and the UConn CLEAR and curriculum ontologies |
| [examples/](examples/) | `verify-pds-blobs.sh` and the joined `creek-clear-classroom.db` |
| [companions/aries-gis-companion/](companions/aries-gis-companion/) | Clean-room ARIES-inspired geospatial companion: canopy change on a synthetic creek grid, ecosystem services estimates, TriG and SQLite exports, local inspector |
| [docs/aries-gis-companion.md](docs/aries-gis-companion.md) | Writeup of the ARIES-inspired geospatial companion |
| [DISCUSSIONS.md](DISCUSSIONS.md) | The four discussion starter threads |
| [skills/field-test/](skills/field-test/) | Field Test skill for people and agents: source audit, knowledge graphs, scored verdict, local verification, claim-backed writeup, and handoff, with install notes in its README |
| [curriculum/research-methods-unit/](curriculum/research-methods-unit/) | Class unit on effective research prompts, methods, skills, and practices, with a worked walkthrough of section 06 of the GIS companion field test |

## Verify the live datasets

The script needs `curl`, `sqlite3` and `sha256sum` (or `shasum` on macOS).

```sh
sh examples/verify-pds-blobs.sh
```

To check one file by hand, download it and compare the checksum. The blob endpoint answers with a redirect, so `curl` needs `-L`.

```sh
curl -fsSL -o creek-reviewed.db 'https://conocybe.us-west.host.bsky.network/xrpc/com.atproto.sync.getBlob?did=did:plc:2mlywtegte2pnyhk6bz4j643&cid=bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy'
sha256sum creek-reviewed.db
sqlite3 creek-reviewed.db "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;"
```

Expected SHA-256 values:

- `creek-reviewed.db`: `db54fbd5ff06d670af290f112ba6203ec73016c518280e4d707ebfb3bbe03f3e`
- `synthetic-creek-practice.db`: `21bce9a0738b6386b69e255bfa52413729750a14f80965490e7e958e02e5ba81`

## License

Code, scripts and schemas in this repository are released under the [MIT License](LICENSE). The datasets published on the PDS and the bundled example database are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
