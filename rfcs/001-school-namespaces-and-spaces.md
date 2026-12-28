# RFC 001: School namespaces and ATProto Spaces

- **Status:** Draft, open for comment
- **Created:** 2026-12-24
- **Discussion:** [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions)

## Summary

This watershed-monitoring program has students measure water at local river stations and a reviewing scientist confirm or reject each reading. Totem, the provenance and knowledge layer, records what each statement claims and who confirmed it inside a user's Dynamic Knowledge Repository. Perceptagon is the hardware framework for the field sensors and stations.

Two synthetic example databases (`creek-reviewed` and `synthetic-creek-practice`) are already public as `town.dbshare.database` records on an ATProto Personal Data Server (PDS), listed on dbshare.town and opened in Datasette Lite. Real public measurements live in `norwalk-river-valley-trail`. A school running many classes needs rules for accounts, names, privacy and review before its data reaches that public end. This RFC proposes those rules. Only the public tier has been tested live so far. Classroom fieldwork has not launched in schools yet.

## Motivation

- ATProto repositories are public by default, so student work needs a private place before review.
- Classes, cohorts and terms multiply quickly, and datasets need predictable names.
- Schools need to retire or hand over a class repository without touching other classes.
- Other apps should be able to read shared datasets, which favors the community lexicon `town.dbshare.database`.

## Proposal

### 1. School accounts

- **Where accounts live.** A school can run its own PDS for institutional accounts or use a managed PDS provider. Either way, each repository is identified by a DID (a decentralized identifier such as `did:plc:...`).
- **DID structure.** Give the school, each classroom and each cohort their own repository where practical. A cohort repository can be closed or handed over at the end of a term without touching other classes.
- **Zero student PII on public records.** Student names, emails, photos and other personally identifying information (PII) stay off public PDS records. Public records use station IDs, reading IDs and role labels. In the live `creek-reviewed` file, the reviewer is recorded only as "reviewing scientist (role only)".
- **Teacher review gate.** A teacher approves each dataset before it is published to a public repository. The `review_decisions` table in `creek-reviewed` already records the reviewer role, the review time, and whether each reading was confirmed or rejected.

### 2. Namespaces and dataset slugs

- **Shared community lexicon.** Use `town.dbshare.database` for any SQLite dataset meant to appear on dbshare.town, so other apps can read it.
- **School and project namespaces.** Use reverse-DNS names under a domain the school controls for records that dbshare.town does not define, such as drafts, review notes, calibration logs and site descriptions. A placeholder such as `org.example-school.creek.site` stands in until a school chooses its domain.
- **Dataset slugs.** Name each dataset `<site>-<cohort>-<term>-<status>`, for example `norwalk-mc01-cohort-a-2026-fall-reviewed`.
- **Practice and reviewed data stay separate.** Keep synthetic practice databases apart from reviewed field databases. The live pair already follows this: `synthetic-creek-practice` and `creek-reviewed` are separate records with separate blobs.

### 3. Three ATProto Spaces tiers

ATProto Spaces, in public beta since December 1, 2026, are containers with access limited to authorized accounts. dbshare.town uses Spaces for its private databases, which are published in an "only-you" personal space of type `town.dbshare.vault`. A school can use the same mechanism to separate three tiers:

| Tier | Who can read | What it holds | Exit condition |
| --- | --- | --- | --- |
| Tier 1: Private classroom Space | The class and its teacher | Raw student field sheets, unverified sensor frames, drafts, grading notes | A teacher checks the readings |
| Tier 2: School and partner QA Space | Teachers, reviewers, GIS and watershed partners | Teacher verification, cross-class QA, partner checks | Review confirmed and student PII removed |
| Tier 3: Public | Anyone | Scrubbed SQLite blob on the public PDS, listed on dbshare.town, opened in Datasette Lite, cited by a signed Nanopublication through the RFC 3986 citation profile (see [RFC 002](002-atproto-nanopub-citations.md)) | Published |

Spaces shared with a group depend on the PDS supporting the Spaces update. Before a school relies on Tier 1 or Tier 2, confirm that its PDS supports Spaces and test group access with practice data.

## Open questions

1. Should each class or each cohort get its own DID, or should one school DID hold all class records in separate collections?
2. Which reverse-DNS prefix should school-specific records use, and who registers it when a school has no domain of its own?
3. Is `<site>-<cohort>-<term>-<status>` the right slug order, and which status values should be allowed (`synthetic-practice`, `draft`, `reviewed`, `superseded`)?
4. Should review decisions live in the SQLite file, in a separate school-namespace record, or in both?
5. Which PDS providers support group Spaces today, and how should a school test that before a term starts?
6. How should a cohort repository be handed over or closed at the end of a term while keeping the published datasets citable?

Please answer in [Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) and cite the question number.
