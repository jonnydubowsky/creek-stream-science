-- Watershed dataset joined to UConn CLEAR local basins through the
-- GeoSPARQL / SOSA / PROV-O / ARIES / Totem DKR ontology design.
-- CLEAR values are real records from the public CLEAR basin layer (1 m, 100 ft), retrieved 2026-12-24.
-- Worked public stream readings come from Save the Sound station STS-NWH-I-01 in norwalk-river-valley-trail (Water Quality Portal).

CREATE TABLE clear_basins (
  basin_uid TEXT PRIMARY KEY,          -- CLEAR local basin ID, cw:LocalBasin
  major TEXT NOT NULL,                 -- cw:MajorBasin
  regional TEXT NOT NULL,              -- cw:RegionalBasin
  subregion TEXT NOT NULL,             -- cw:SubregionalBasin
  a_ws REAL NOT NULL,                  -- basin acres
  a_wci REAL NOT NULL,                 -- upland watershed acres, cw:UplandWatershed
  a_bci REAL NOT NULL,                 -- 100-ft riparian acres, cw:RiparianZone100ft
  a_wbd REAL,                          -- waterbody acres
  a_wci_nat REAL, p_wci_nat REAL, a_wci_ic REAL, p_wci_ic REAL, a_wci_ag REAL, p_wci_ag REAL,
  a_bci_nat REAL, p_bci_nat REAL, a_bci_ic REAL, p_bci_ic REAL, a_bci_ag REAL, p_bci_ag REAL,
  wci REAL NOT NULL,                   -- Watershed Condition Index
  bci REAL NOT NULL,                   -- Buffer Condition Index
  wgt_cci REAL NOT NULL,               -- weighted Combined Condition Index
  policy TEXT NOT NULL CHECK (policy IN ('Conservation','Recovery','Mitigation')),
  ef REAL NOT NULL,                    -- Nitrogen Enrichment Factor
  tn_tons REAL,
  landcover_year INTEGER NOT NULL DEFAULT 2016,
  source_url TEXT NOT NULL,
  basin_iri TEXT NOT NULL UNIQUE       -- https://creek.example/data/basin/<basin_uid>
);

CREATE TABLE clear_towns (
  town TEXT PRIMARY KEY, county TEXT NOT NULL, a_town REAL,
  cnt_basin INTEGER, cnt_conservation INTEGER, cnt_recovery INTEGER, cnt_mitigation INTEGER,
  p_conservation REAL, p_recovery REAL, p_mitigation REAL
);

-- Stations hold public Water Quality Portal coordinates and the verified UConn CLEAR basin join.
CREATE TABLE stations (
  station_id TEXT PRIMARY KEY,
  station_label TEXT NOT NULL,
  stream_reach TEXT NOT NULL,
  latitude REAL, longitude REAL,       -- approximate; round before publishing (RFC 003)
  coordinate_precision TEXT NOT NULL DEFAULT 'approximate',
  basin_uid TEXT REFERENCES clear_basins(basin_uid),
  basin_join_method TEXT,              -- e.g. point_in_polygon on CLEAR basin polygons
  station_iri TEXT NOT NULL UNIQUE
);

-- Long-format classroom observations (SOSA). One row per reading per property.
CREATE TABLE classroom_observations (
  observation_id TEXT PRIMARY KEY,
  source_reading_id TEXT,              -- activity_id in wqp_water_quality (norwalk-river-valley-trail)
  station_id TEXT NOT NULL REFERENCES stations(station_id),
  observed_at TEXT NOT NULL,           -- ISO 8601
  observed_property TEXT NOT NULL CHECK (observed_property IN
    ('waterClarity','waterTemperature','dissolvedOxygen','canopyCover','specificConductance')),
  value REAL NOT NULL,
  unit TEXT NOT NULL,
  made_by_sensor TEXT NOT NULL,        -- sensor or method label
  synthetic INTEGER NOT NULL DEFAULT 1,
  observation_iri TEXT NOT NULL UNIQUE
);

CREATE TABLE review_decisions (
  decision_id TEXT PRIMARY KEY,
  source_reading_id TEXT NOT NULL,
  reviewed_at TEXT NOT NULL,
  reviewer_role TEXT NOT NULL,         -- role only, never a personal name
  status TEXT NOT NULL CHECK (status IN ('confirmed','rejected')),
  reason TEXT
);

CREATE TABLE discrepancy_flags (
  flag_id TEXT PRIMARY KEY,
  basin_uid TEXT NOT NULL REFERENCES clear_basins(basin_uid),
  station_id TEXT NOT NULL REFERENCES stations(station_id),
  flag_type TEXT NOT NULL CHECK (flag_type IN
    ('consistent_with_baseline','possible_landcover_drift','field_check_needed','data_quality_hold')),
  evidence TEXT NOT NULL,
  claim_status TEXT NOT NULL CHECK (claim_status IN ('proposed','confirmed','held','rejected')),
  flag_iri TEXT NOT NULL UNIQUE
);

CREATE TABLE scenario_runs (
  scenario_id TEXT PRIMARY KEY,
  basin_uid TEXT NOT NULL REFERENCES clear_basins(basin_uid),
  label TEXT NOT NULL,
  d_upland_impervious_ac REAL NOT NULL DEFAULT 0,   -- Scenario Builder: Impervious Change within Upland
  d_upland_aglike_ac REAL NOT NULL DEFAULT 0,
  d_riparian_impervious_ac REAL NOT NULL DEFAULT 0,
  d_riparian_aglike_ac REAL NOT NULL DEFAULT 0,
  managed_wci REAL NOT NULL, managed_bci REAL NOT NULL,
  managed_cci REAL NOT NULL, managed_ef REAL NOT NULL,
  managed_category TEXT NOT NULL CHECK (managed_category IN ('Conservation','Recovery','Mitigation')),
  method TEXT NOT NULL,                -- approximation note
  scenario_iri TEXT NOT NULL UNIQUE
);

CREATE TABLE strategy_briefs (
  brief_id TEXT PRIMARY KEY,
  basin_uid TEXT NOT NULL REFERENCES clear_basins(basin_uid),
  recovery_category TEXT NOT NULL CHECK (recovery_category IN ('Conservation','Recovery','Mitigation')),
  strategy_focus TEXT NOT NULL,        -- CLEAR strategy text for the category
  recommended_scenario_id TEXT REFERENCES scenario_runs(scenario_id),
  audience TEXT NOT NULL,              -- e.g. municipal land-use review, NEMO program
  claim_status TEXT NOT NULL CHECK (claim_status IN ('proposed','confirmed','held','rejected'))
);

-- Maps every SQLite column used above to its ontology term.
CREATE TABLE ontology_map (
  table_name TEXT NOT NULL,
  column_name TEXT NOT NULL,
  ontology_term TEXT NOT NULL,
  vocabulary TEXT NOT NULL,
  PRIMARY KEY (table_name, column_name)
);

CREATE TABLE sha256_receipts (
  receipt_id TEXT PRIMARY KEY,
  subject TEXT NOT NULL,
  sha256 TEXT NOT NULL,
  recorded_at TEXT NOT NULL
);
