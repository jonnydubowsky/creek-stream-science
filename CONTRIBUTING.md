# Contributing

Creek Stream Science is a classroom stream-science project that shares reviewed water readings as SQLite files on ATProto, listed on dbshare.town and opened in Datasette Lite. Totem is the provenance and knowledge layer that records what each statement claims and who confirmed it, and Perceptagon is the hardware framework for the field sensors and stations. This repository collects the schemas, proposals and checks behind that setup, and it welcomes input from teachers, researchers, data stewards and tool builders.

## Ways to take part

**Comment on an RFC.** Each file in `rfcs/` ends with open questions. Reply in [Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) and name the RFC and question number, for example "RFC 001, question 2".

**Propose a namespace convention.** Open an issue with the [Namespace proposal](.github/ISSUE_TEMPLATE/namespace-proposal.md) template. Include the record type or dataset name, an example, and the problem the convention solves. Pull requests that edit an RFC are welcome too.

**Share a school or site setup.** Post in Discussions with the [School or site setup](.github/ISSUE_TEMPLATE/school-site-setup.md) template as a guide. Describe the account layout, the PDS, the classes or cohorts, and the sites involved.

## Privacy rules for contributions

- Leave out student names, emails, photos and any other personally identifying information (PII). Use station IDs, reading IDs and role labels.
- Round or omit coordinates for sensitive habitats and private-property access points.
- Never paste passwords, app passwords, API keys or tokens.

## Checking changes

Before opening a pull request that touches schemas or examples, run the verification script. It needs `curl`, `sqlite3` and `sha256sum` (or `shasum` on macOS).

sh examples/verify-pds-blobs.sh

TriG files should parse with an RDF 1.1 parser such as rdflib.

## License

Contributions to code, scripts and schemas are accepted under the MIT License. Sample classroom datasets are CC0 1.0.
