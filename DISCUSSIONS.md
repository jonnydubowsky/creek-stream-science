# Discussions

[GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) is the long-form place to ask questions, share replications and critique the research behind this repository. Bluesky threads carry short announcements and quick replies. Discussions keep each topic in one thread that later readers can find and search.

In watershed-monitoring fieldwork, students log water clarity, temperature, dissolved oxygen and canopy cover at stations along local streams with Perceptagon sensors, and reviewers confirm the records in Totem, the provenance layer inside each user's Dynamic Knowledge Repository (DKR). This repository holds the open watershed-monitoring curriculum and public stream dataset for that loop. The four threads below cover the main ways readers arrive from Bluesky and the concept-space posts.

## How to take part

1. Pick the thread that matches the question, or start a new thread in the category named below.
2. Say what was tried, with the dataset name, file path or link.
3. Say whether each number comes from real public data ([UConn CLEAR](https://s.uconn.edu/wshedtool), USGS, Water Quality Portal, OpenStreetMap) or from synthetic example readings (the `creek-reviewed` and `synthetic-creek-practice` databases).
4. Leave out student names, emails, photos and other personal information. Round or omit coordinates for sensitive sites (see [RFC 003](rfcs/003-site-records-and-privacy-masking.md)).

## Thread 1. Watershed data and local replication

**Category:** Show and tell

**Title:** Watershed data and local replication: bring another river into the SQLite and Datasette Lite format

The [Norwalk River Valley Trail database](https://dbshare.town/@jonnydubowsky.bsky.social/norwalk-river-valley-trail) holds real public data: 79 [UConn CLEAR](https://s.uconn.edu/wshedtool) local basins, CLEAR town summaries, 18 trail access points and 30 OpenStreetMap trail segments, USGS 01209700 daily discharge, and Water Quality Portal results including 8 paired 0.5 m readings at Save the Sound station STS-NWH-I-01. It is published as a `town.dbshare.database` record on ATProto and opens in Datasette Lite in the browser. The [NRVT watershed atlas](https://nrvt-watershed-atlas.pages.dev/) charts the same records.

This thread is for anyone who wants to build the same kind of database for another river or watershed.

Questions to start:

1. Which river or watershed would be useful to add next, and which public sources cover it?
2. Does the NRVT table layout (basins, towns, access points, flows, water quality results, `data_sources`) fit that watershed, or which tables need to change?
3. Which checks confirm that every row cites its public source?
4. Share a link to a replicated database, with row counts per table and the source list.

## Thread 2. ATProto and Nanopublications provenance

**Category:** Ideas

**Title:** ATProto and Nanopublications provenance: citing a dbshare.town SQLite file by its blob CID

A SQLite file published on ATProto has a record URI and a blob CID (a content hash of the exact file). A signed Nanopublication can cite that exact file, so a later reader can check that the claim refers to the bytes that were reviewed. Standard `at://` addresses break in some RDF tools, because the colon in `did:plc:` reads as a port number. [RFC 002](rfcs/002-atproto-nanopub-citations.md) proposes an RFC 3986 safe citation profile, and [Citing ATProto Records in Signed Nanopublications](https://atproto-nanopub-interop.pages.dev/) explains the bridge, with 18 of 18 tests passing.

Questions to start:

1. Does the RFC 3986 safe profile in RFC 002 keep citations readable and resolvable in the RDF tools in use?
2. Should a citation carry the blob CID, the record URI, or both, when a record is later updated with a new file?
3. How should a Nanopublication mark a cited dataset as synthetic example data or real public data?
4. Answer the open questions at the end of RFC 002 by number.

## Thread 3. Cybernetic AI paper and closed-loop review

**Category:** General

**Title:** Cybernetic AI paper and closed-loop review: critique, citations and open questions

The research synthesis [*Cybernetic AI through Dual-Ended Graph Governance*](paper/thesis.md) describes a closed loop: Perceptagon sensing, external memory in the DKR, schema-checked model output, human review recorded by Totem as signed provenance, and public distribution. ARIES / k.LAB semantic modeling and [UConn CLEAR](https://s.uconn.edu/wshedtool) basin scores add the geospatial layer. Other editions: the [web reading edition](https://cybernetic-ai-paper.pages.dev/), the [interactive poster](https://cybernetic-ai-poster.apps.grok.bot) and the [print PDF](paper/cybernetic-ai-thesis.pdf).

Questions to start:

1. Which claims in the paper need a stronger citation or a clearer statement of evidence?
2. Do the capability names in Section 2 match current research usage?
3. Section 5 asks whether signed classroom observations can update CLEAR's Recovery Category for the basins that contain the stations. What study design would answer that?
4. Which related work on dual-ended graph governance, provenance or cybernetic control is missing?

Quote the section number when commenting, for example "Section 3, Stage 4".

## Thread 4. Curriculum, fieldwork and open-weights school hardware

**Category:** Q&A

**Title:** Curriculum, fieldwork and open-weights school hardware: teachers, students and local models

The [four-unit watershed lesson plan](curriculum/lesson-plan.md) joins public Save the Sound Water Quality Portal readings at STS-NWH-I-01 with [UConn CLEAR](https://s.uconn.edu/wshedtool) basin scores. Canopy cover is a field measurement students will take. The [Stream Science Lab](https://stream-science-lab.pages.dev/) turns peer-reviewed stream science into interactive classroom labs. [Open-weights models and educational harnesses for schools](https://school-open-weights.pages.dev/) covers running local models on school hardware.

Questions to start:

1. Which unit of the lesson plan fits an existing class schedule, and what would need to change?
2. Which field methods and equipment does the class use for water clarity, temperature, dissolved oxygen and canopy cover?
3. What school hardware is available for local models, and which model sizes run on it?
4. How should student work be reviewed and confirmed before it is shared, while keeping student identities private?

## Existing RFC and setup threads

- RFC comments: name the RFC and question number.
- Namespace proposals: use the [Namespace proposal](.github/ISSUE_TEMPLATE/namespace-proposal.md) issue template.
- School or site setups: use the [School or site setup](.github/ISSUE_TEMPLATE/school-site-setup.md) issue template or the matching discussion form.
