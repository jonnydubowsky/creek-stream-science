CREATE TABLE sites (
  site_id TEXT PRIMARY KEY,
  site_name TEXT NOT NULL,
  habitat TEXT NOT NULL
);
CREATE TABLE sample_runs (
  run_id TEXT PRIMARY KEY,
  site_id TEXT NOT NULL REFERENCES sites(site_id),
  run_date TEXT NOT NULL,
  weather TEXT NOT NULL
);
CREATE TABLE sensor_readings (
  reading_id INTEGER PRIMARY KEY,
  run_id TEXT NOT NULL REFERENCES sample_runs(run_id),
  parameter TEXT NOT NULL,
  value REAL NOT NULL,
  unit TEXT NOT NULL
);
CREATE TABLE practice_queries (
  query_id INTEGER PRIMARY KEY,
  level TEXT NOT NULL,
  question TEXT NOT NULL,
  sql_answer TEXT NOT NULL
);
CREATE TABLE _license (license TEXT NOT NULL, url TEXT NOT NULL);
