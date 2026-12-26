# RFC 002: Citing ATProto records from signed Nanopublications

- **Status:** Draft, open for comment
- **Created:** 2026-12-24
- **Discussion:** [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions)
- **Background:** [Citing ATProto Records in Signed Nanopublications](https://atproto-nanopub-interop.shuriq-concept-space.pages.dev/)

## Summary

In the stream-science watershed-monitoring program, a reviewed SQLite dataset can be published as a `town.dbshare.database` record on an ATProto PDS. A Nanopublication is a second form of publishing: a small signed claim with its provenance, identified by a Trusty URI content hash. For this program, one Nanopublication could state a reviewed finding, such as "6 of 8 readings at station MC-01 were confirmed", and point to the dataset it came from. Totem, the provenance and knowledge layer inside a user's Dynamic Knowledge Repository, records those statements and confirmations.

This RFC describes why the standard `at://did:plc:...` address breaks in some RDF and Nanopublication tools, and proposes an RFC 3986 safe citation profile that keeps the link intact.

## The problem

A canonical AT-URI with a DID authority looks like this:

```
at://did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/creek-reviewed
```

The DID sits in the authority slot after `at://`. RFC 3986 section 3.2 defines `authority = [ userinfo "@" ] host [ ":" port ]`, and `:` is not allowed in the host. A colon there starts the port, and a port must be digits, so `plc` is rejected. The ATProto specification notes that AT-URIs "are not fully compliant with either RFC-3986 or the WHATWG URL Standard". AT-URIs whose authority is a handle, such as `at://example.bsky.social/...`, have no colon in the authority and parse without trouble.

Observed in local tests with synthetic data:

- **TriG rejected.** nanopub-sign 0.2.0 (nanopub-rs) reports `Invalid character 'p'`, and nanopub-java 1.109.0 reports `absolute or empty path expected`.
- **Silent loss in JSON-LD.** nanopub-rs accepted and signed the same Nanopublication as JSON-LD, and the signed result verified, but 30 input quads became 29 content quads. The triple holding the AT-URI was dropped with no warning. For provenance data this matters: a signed claim can lose its dataset link and still verify.

## Proposal: RFC 3986 safe citation profile

For an AT-URI with a DID authority, write the RDF node IRI in the DID-URL form `did:plc:<id>/<collection>/<rkey>`. It has no `//`, so its colons are in the path and are legal. For a handle authority, the AT-URI itself is valid and is the node IRI.

The node is typed `atproto:RecordRef` and carries:

| Property | Value | Purpose |
| --- | --- | --- |
| `dct:identifier` | The exact AT-URI string | Makes decoding exact, character for character |
| `atproto:repo` | The DID (as an IRI) or the handle (as a literal) | Names the repository |
| `atproto:authorityKind` | `"did"` or `"handle"` | Tells a decoder how to rebuild the AT-URI |
| `atproto:collection`, `atproto:rkey` | Record parts | Lets SPARQL query the parts |
| `atproto:cid` | Record or blob CID | Pins one exact version |
| `atproto:blob` | `ipfs://<cid>` | Links the CID as a content-addressed IRI |

The namespace `https://w3id.org/atproto/ns#` is a placeholder until the communities agree on one.

Example for the live `creek-reviewed` record:

```turtle
@prefix dct: <http://purl.org/dc/terms/> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix atproto: <https://w3id.org/atproto/ns#> .

<did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/creek-reviewed>
    a dcat:Dataset, atproto:RecordRef ;
    dct:identifier "at://did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/creek-reviewed" ;
    atproto:repo <did:plc:2mlywtegte2pnyhk6bz4j643> ;
    atproto:authorityKind "did" ;
    atproto:collection "town.dbshare.database" ;
    atproto:rkey "creek-reviewed" ;
    atproto:cid "bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy" ;
    atproto:blob <ipfs://bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy> .
```

A bidirectional bridge applies this projection before signing and decodes it back to the AT-URI afterward. In local tests, projected Nanopublications were signed by nanopub-rs with a Trusty URI, all projected quads survived signing, and the AT-URI decoded back exactly. The test suite passed 18 of 18 tests.

Trade-offs:

- Consumers must know the profile to recover the AT-URI from the node IRI alone, which is why the `dct:identifier` literal is always included.
- The profile adds up to 8 triples per cited record.
- Existing Nanopublications that use the bare DID-URL form stay compatible, because the node IRI is the same.

## Which identifiers to cite

A Nanopublication that cites the record URI together with the blob CID stays tied to one exact version of the file. If the dataset is updated, the blob CID changes and the record URI stays the same, so the citation still shows which version was used.

| Piece | Live identifier for `creek-reviewed` |
| --- | --- |
| ATProto record URI | `at://did:plc:2mlywtegte2pnyhk6bz4j643/town.dbshare.database/creek-reviewed` |
| Record CID | `bafyreicgsdwn7rkuevzyfiu37nrq7ous6l4xd7qlf4wklyjt3i2zivy55a` |
| SQLite blob CID | `bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy` |
| File SHA-256 | `db54fbd5ff06d670af290f112ba6203ec73016c518280e4d707ebfb3bbe03f3e` |

## Open questions

1. Should ATProto-to-Nanopublication citations standardize on the DID-URL form, on the `dct:identifier` literal, or require both?
2. Which namespace should replace the `https://w3id.org/atproto/ns#` placeholder, and who should host it?
3. Should a citation pin the record CID, the blob CID, or both, when a dataset can be updated in place?
4. Should Nanopublication tools reject JSON-LD that contains an invalid IRI, so dropped links fail loudly?
5. How should a Nanopublication record that a cited dataset was superseded by a later review?

Please answer in [Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) and cite the question number.
