# RFC 003: Site records and coordinate privacy

- **Status:** Draft, open for comment
- **Created:** 2026-12-24
- **Discussion:** [GitHub Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions)

## Summary

This watershed-monitoring program has students measure water at local river stations and a reviewing scientist confirm or reject each reading. Perceptagon is the hardware framework for the field sensors and stations. Totem, the provenance and knowledge layer inside a user's Dynamic Knowledge Repository, records what each statement claims and who confirmed it.

Readings only make sense when tied to the place they came from. This RFC proposes how site records are organized: station IDs, watershed transects, calibration logs, seasonal baselines, coordinate privacy, and links to GIS layers, ecosystem services layers and 3D site models. It builds on the account and namespace rules in [RFC 001](001-school-namespaces-and-spaces.md).

## Current state

The live `creek-reviewed` database has a `stations` table:

```sql
CREATE TABLE stations (
  station_id TEXT PRIMARY KEY,
  station_label TEXT NOT NULL,
  stream_reach TEXT NOT NULL,
  latitude REAL, longitude REAL,
  notes TEXT
);
```

It holds one synthetic example station, `MC-01` ("Main channel station MC-01", Norwalk River, lower reach). Its notes say the coordinates are an approximate reach location. Every row in `field_readings` links back to `stations` through `station_id`. The lesson plan uses a different worked station: public Save the Sound station `STS-NWH-I-01` in `norwalk-river-valley-trail`.

## Proposal

- **Station IDs and transects.** Give each monitoring station a stable ID, such as `MC-01`, and record its watershed transect. Every reading links back to its station, and station IDs never change once published.
- **Calibration logs.** Keep calibration checks for each Perceptagon hardware station with the site record, so a rejected reading can be compared with the station's calibration history. Calibration logs can live in a school-namespace record (see RFC 001) while drafts are under review.
- **Seasonal baselines.** Save a dated snapshot of each site's database each season or term, so later readings can be compared with the baseline. Each snapshot is its own dataset with its own blob CID, which keeps earlier citations exact (see [RFC 002](002-atproto-nanopub-citations.md)).
- **Coordinate privacy.** Round or omit coordinates for sensitive habitats and private-property access points before publishing. The published coordinates should be labeled as approximate when they are rounded.
- **GIS, ecosystem services and 3D links.** Link each site's SQLite database to its GIS layers, ecosystem services model layers and 3D site model, and cite the dataset's record URI and blob CID from those layers so the map and the data point to the same version.

### Suggested site record fields

| Field | Example | Notes |
| --- | --- | --- |
| `site_id` | `norwalk-mc01` | Stable, lowercase, used in dataset slugs |
| `station_ids` | `MC-01` | One or more stations at the site |
| `stream_reach` | `Norwalk River, lower reach` | Watershed and reach label |
| `transect` | `T-01` | Optional transect label |
| `coordinates` | `41.12, -73.41` | Rounded for public records, or omitted |
| `coordinate_precision` | `approximate` | States whether coordinates are exact, rounded or omitted |
| `calibration_log` | Record URI | Link to the latest calibration checks |
| `baseline_snapshot` | Record URI and blob CID | Dated seasonal baseline |
| `gis_layers` | Layer URLs | GIS and ecosystem services layers for the site |
| `site_model` | Model URL | 3D site model, when one exists |

These fields are a starting point for discussion. They are not yet a published lexicon.

## Open questions

1. Should site records be a table inside each SQLite file, a separate school-namespace ATProto record, or both?
2. How much coordinate rounding is enough for sensitive habitats: two decimal places (about 1 km), three (about 100 m), or omission?
3. Who decides that a site is sensitive, and how is that decision recorded?
4. Should calibration logs be public with the reviewed dataset, or stay in the school and partner QA Space?
5. How should seasonal baselines be named so that dataset slugs show which season a snapshot covers?
6. Which identifiers should GIS layers and 3D models cite: the record URI, the blob CID, or both?

Please answer in [Discussions](https://github.com/jonnydubowsky/creek-stream-science/discussions) and cite the question number.
