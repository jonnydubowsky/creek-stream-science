# Contributing

In watershed-monitoring fieldwork, students log water clarity, temperature, dissolved oxygen and canopy cover at stations along local streams with Perceptagon sensors, and reviewers confirm the records in Totem, the provenance layer inside each user's Dynamic Knowledge Repository (DKR). The open watershed-monitoring curriculum and public stream dataset in this repository document that loop. Reviewed readings are shared as SQLite files on ATProto, listed on dbshare.town and opened in Datasette Lite. This repository collects the schemas, proposals, curriculum files, checks and research paper behind that setup, and it welcomes input from teachers, researchers, data stewards and tool builders.

## Ways to take part

**Join a discussion thread.** [DISCUSSIONS.md](DISCUSSIONS.md) lists four starter threads: watershed data and local replication, ATProto and Nanopublications provenance, the Cybernetic AI paper and closed-loop review, and curriculum, fieldwork and open-weights school hardware. Reply in the thread that matches the question.

**Comment on an RFC.** Each file in `rfcs/` ends with open questions. Reply in [Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) and name the RFC and question number, for example "RFC 001, question 2".

**Propose a namespace convention.** Open an issue with the [Namespace proposal](.github/ISSUE_TEMPLATE/namespace-proposal.md) template. Include the record type or dataset name, an example, and the problem the convention solves. Pull requests that edit an RFC are welcome too.

**Share a school or site setup.** Post in Discussions with the [School or site setup](.github/ISSUE_TEMPLATE/school-site-setup.md) template as a guide. Describe the account layout, the PDS, the classes or cohorts, and the sites involved.

**Replicate a watershed database.** Build the NRVT SQLite format for another river or watershed and share it in the watershed data thread. List each table, its row count and its public source.

**Comment on the research paper.** Open a comment in the paper thread, or a pull request against [`paper/`](paper/), and cite the section number.

## Data labels

Say whether each number comes from real public data (UConn CLEAR, USGS, Water Quality Portal, OpenStreetMap) or from synthetic example readings (the practice databases and lesson station readings).

## Privacy rules for contributions

- Leave out student names, emails, photos and any other personally identifying information (PII). Use station IDs, reading IDs and role labels.
- Round or omit coordinates for sensitive habitats and private-property access points.
- Never paste passwords, app passwords, API keys or tokens.

## Checking changes

Before opening a pull request that touches schemas or examples, run the verification script. It needs `curl`, `sqlite3` and `sha256sum` (or `shasum` on macOS).

```sh
sh examples/verify-pds-blobs.sh
```

TriG files should parse with an RDF 1.1 parser such as rdflib.

## License

Contributions to code, scripts and schemas are accepted under the MIT License. Sample datasets are CC0 1.0.
