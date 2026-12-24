# Creek Stream Science

Creek is a classroom stream-science project. Students visit local river stations, measure turbidity (how cloudy the water is), conductivity and water temperature, and write the readings on field sheets. A reviewing scientist confirms or rejects each reading before anyone relies on it.

Two other project names appear in this repository:

- **Perceptagon** is the hardware framework: the physical field sensors and monitoring stations.
- **Totem** is the software provenance and knowledge layer. It records what each statement claims and who confirmed it, inside a user's Dynamic Knowledge Repository (DKR), which holds their Totem Persona data and all their knowledge graphs.

This repository is the public home for the schemas, proposals (RFCs) and checks that let classes share reviewed creek data as SQLite files on ATProto (the protocol behind Bluesky), list them on [dbshare.town](https://dbshare.town), open them in Datasette Lite, and cite them from signed Nanopublications (small signed claims with provenance). It is also the place to discuss namespace decisions, school setup and site records in the open.

All classroom data referenced here are synthetic examples.

## Live datasets

Two SQLite databases are published as `town.dbshare.database` records on an ATProto Personal Data Server (PDS). Both are licensed CC0 1.0.

| Dataset | dbshare.town | Datasette Lite | Raw record on pdsls.dev | Contents |
| --- | --- | --- | --- | --- |
| `creek-reviewed` | [page](https://dbshare.town/@jonnydubowsky.bsky.social/creek-reviewed) | [field_readings](https://lite.datasette.io/?url=https%3A%2F%2Fconocybe.us-west.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%253Aplc%253A2mlywtegte2pnyhk6bz4j643%26cid%3Dbafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy%26name%3D%2Fcreek-reviewed.db#/creek-reviewed/field_readings) | [record](https://pdsls.dev/at://did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/creek-reviewed) | 4 tables: `stations` (1 row), `field_readings` (8), `review_decisions` (8: 6 confirmed, 2 rejected), `sha256_receipts` (8) |
| `synthetic-creek-practice` | [page](https://dbshare.town/@jonnydubowsky.bsky.social/synthetic-creek-practice) | [sensor_readings](https://lite.datasette.io/?url=https%3A%2F%2Fconocybe.us-west.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%253Aplc%253A2mlywtegte2pnyhk6bz4j643%26cid%3Dbafkreibbxtu2a44lmodlnhrflp5feqjxff2qufhybfsusdt6swhafzn2qe%26name%3D%2Fsynthetic-creek-practice.db#/synthetic-creek-practice/sensor_readings) | [record](https://pdsls.dev/at://did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/synthetic-creek-practice) | 5 tables: `sites` (3 rows), `sample_runs` (6), `sensor_readings` (24), `practice_queries` (7), `_license` (1) |

The reviewed dataset pairs with a signed Nanopublication that cites the dataset's record URI and blob CID. The citation method is described in [Citing ATProto Records in Signed Nanopublications](https://atproto-nanopub-interop.shuriq-concept-space.pages.dev/) and proposed for discussion in [RFC 002](rfcs/002-atproto-nanopub-citations.md).

## Opening RFCs

| RFC | Topic | Status |
| --- | --- | --- |
| [001](rfcs/001-school-namespaces-and-spaces.md) | School accounts, namespaces, dataset slugs and three ATProto Spaces tiers | Draft, open for comment |
| [002](rfcs/002-atproto-nanopub-citations.md) | Citing ATProto records from signed Nanopublications with an RFC 3986 safe profile | Draft, open for comment |
| [003](rfcs/003-site-records-and-privacy-masking.md) | Site records, station IDs, calibration logs, seasonal baselines and coordinate privacy | Draft, open for comment |

Comment on any RFC in [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions), or open an issue with one of the [issue templates](.github/ISSUE_TEMPLATE/). See [CONTRIBUTING.md](CONTRIBUTING.md) for how to take part.

## Repository layout

| Path | Contents |
| --- | --- |
| `rfcs/` | Opening proposals for namespaces, citations and site records |
| `schemas/creek-reviewed.sql` | Table definitions extracted from the live `creek-reviewed.db` blob |
| `schemas/synthetic-creek-practice.sql` | Table definitions extracted from the live `synthetic-creek-practice.db` blob |
| `schemas/town.dbshare.database.example.json` | Annotated example of a `town.dbshare.database` record |
| `schemas/totem-claim-template.trig` | W3C RDF 1.1 TriG template: raw observations, proposed claim, reviewer-confirmed claim, provenance |
| `examples/verify-pds-blobs.sh` | Downloads both live blobs, checks SHA-256, tables and row counts |
| [`companions/aries-gis-companion/`](companions/aries-gis-companion/) | Clean-room ARIES-inspired geospatial companion: canopy change on a synthetic creek grid, ecosystem services estimates, TriG and SQLite exports, local inspector |
| [`docs/aries-gis-companion.md`](docs/aries-gis-companion.md) | Writeup of the ARIES-inspired geospatial companion |

## Companions

- [`companions/aries-gis-companion/`](companions/aries-gis-companion/) is a clean-room geospatial companion inspired by the ARIES / k.LAB pattern of semantic observation. It compares synthetic 2019 and 2025 creek canopy grids, detects canopy loss along the riparian buffer, estimates sediment retention and turbidity attenuation, and exports a five-graph TriG provenance bundle for Totem plus a SQLite file ready for a `town.dbshare.database` record. The writeup is in [`docs/aries-gis-companion.md`](docs/aries-gis-companion.md).

## Verify the live datasets

The script needs `curl`, `sqlite3` and `sha256sum` (or `shasum` on macOS).

sh examples/verify-pds-blobs.sh

To check one file by hand, download it and compare the checksum. The blob endpoint answers with a redirect, so `curl` needs `-L`.

curl -fsSL -o creek-reviewed.db 'https://conocybe.us-west.host.bsky.network/xrpc/com.atproto.sync.getBlob?did=did:plc:2mlywtegte2pnyhk6bz4j643&cid=bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy'
sha256sum creek-reviewed.db
sqlite3 creek-reviewed.db "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;"

Expected SHA-256 values:

- `creek-reviewed.db`: `db54fbd5ff06d670af290f112ba6203ec73016c518280e4d707ebfb3bbe03f3e`
- `synthetic-creek-practice.db`: `21bce9a0738b6386b69e255bfa52413729750a14f80965490e7e958e02e5ba81`

## License

Code, scripts and schemas in this repository are released under the [MIT License](LICENSE). The sample classroom datasets published on the PDS are released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
