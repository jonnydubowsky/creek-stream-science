CREATE TABLE stations (
  station_id TEXT PRIMARY KEY,
  station_label TEXT NOT NULL,
  stream_reach TEXT NOT NULL,
  latitude REAL, longitude REAL,
  notes TEXT
);
CREATE TABLE field_readings (
  reading_id TEXT PRIMARY KEY,
  station_id TEXT NOT NULL REFERENCES stations(station_id),
  sampled_at TEXT NOT NULL,
  turbidity_ntu REAL NOT NULL,
  conductivity_us_cm REAL NOT NULL,
  water_temp_c REAL NOT NULL,
  method TEXT NOT NULL,
  source_sheet_sha256 TEXT NOT NULL
);
CREATE TABLE review_decisions (
  decision_id TEXT PRIMARY KEY,
  reading_id TEXT NOT NULL REFERENCES field_readings(reading_id),
  reviewed_at TEXT NOT NULL,
  reviewer_role TEXT NOT NULL,
  status TEXT NOT NULL CHECK (status IN ('confirmed','rejected')),
  reason TEXT
);
CREATE TABLE sha256_receipts (
  receipt_id TEXT PRIMARY KEY,
  subject_table TEXT NOT NULL,
  subject_id TEXT NOT NULL,
  sha256 TEXT NOT NULL,
  recorded_at TEXT NOT NULL
);
