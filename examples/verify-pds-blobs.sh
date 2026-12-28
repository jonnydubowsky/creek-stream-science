#!/bin/sh
# Verify the two live synthetic example SQLite databases on the ATProto PDS.
#
# Downloads each blob with curl (the blob endpoint answers with a 307 redirect,
# so -L is required), checks its SHA-256, and checks table names and row counts
# with sqlite3. Exits 0 only when every check passes.
#
# Needs: curl, sqlite3, and sha256sum (or shasum on macOS).
set -eu

PDS="https://conocybe.us-west.host.bsky.network"
DID="did:plc:2mlywtegte2pnyhk6bz4j643"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
FAIL=0

if command -v sha256sum >/dev/null 2>&1; then
  sha() { sha256sum "$1" | cut -d' ' -f1; }
elif command -v shasum >/dev/null 2>&1; then
  sha() { shasum -a 256 "$1" | cut -d' ' -f1; }
else
  echo "error: sha256sum or shasum is required" >&2; exit 2
fi
command -v sqlite3 >/dev/null 2>&1 || { echo "error: sqlite3 is required" >&2; exit 2; }
command -v curl >/dev/null 2>&1 || { echo "error: curl is required" >&2; exit 2; }

check() {
  label="$1"; actual="$2"; expected="$3"
  if [ "$actual" = "$expected" ]; then
    echo "  PASS $label: $actual"
  else
    echo "  FAIL $label: got '$actual', expected '$expected'"
    FAIL=1
  fi
}

verify() {
  name="$1"; cid="$2"; want_sha="$3"; want_tables="$4"; shift 4
  file="$WORK/$name.db"
  echo "$name"
  curl -fsSL -o "$file" "$PDS/xrpc/com.atproto.sync.getBlob?did=$DID&cid=$cid"
  check "bytes" "$(wc -c < "$file" | tr -d ' ')" "$1"
  check "sha256" "$(sha "$file")" "$want_sha"
  check "sqlite header" "$(head -c 15 "$file")" "SQLite format 3"
  tables="$(sqlite3 "$file" "SELECT group_concat(name, ',') FROM (SELECT name FROM sqlite_master WHERE type='table' ORDER BY name);")"
  check "tables" "$tables" "$want_tables"
  shift
  for spec in "$@"; do
    t="${spec%%=*}"; n="${spec#*=}"
    check "rows $t" "$(sqlite3 "$file" "SELECT COUNT(*) FROM \"$t\";")" "$n"
  done
}

verify creek-reviewed \
  bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy \
  db54fbd5ff06d670af290f112ba6203ec73016c518280e4d707ebfb3bbe03f3e \
  "field_readings,review_decisions,sha256_receipts,stations" \
  36864 field_readings=8 review_decisions=8 sha256_receipts=8 stations=1

verify synthetic-creek-practice \
  bafkreibbxtu2a44lmodlnhrflp5feqjxff2qufhybfsusdt6swhafzn2qe \
  21bce9a0738b6386b69e255bfa52413729750a14f80965490e7e958e02e5ba81 \
  "_license,practice_queries,sample_runs,sensor_readings,sites" \
  32768 _license=1 practice_queries=7 sample_runs=6 sensor_readings=24 sites=3

# Review outcomes in the reviewed dataset: 6 confirmed, 2 rejected
curl -fsSL -o "$WORK/creek-reviewed.db" "$PDS/xrpc/com.atproto.sync.getBlob?did=$DID&cid=bafkreig3kt55l7yg2zyk6kipcev2mib6y4ybnriyfahe24d6x6z3xyb7hy"
echo "creek-reviewed review outcomes"
check "confirmed" "$(sqlite3 "$WORK/creek-reviewed.db" "SELECT COUNT(*) FROM review_decisions WHERE status='confirmed';")" 6
check "rejected" "$(sqlite3 "$WORK/creek-reviewed.db" "SELECT COUNT(*) FROM review_decisions WHERE status='rejected';")" 2

if [ "$FAIL" -eq 0 ]; then
  echo "All checks passed."
else
  echo "One or more checks failed." >&2
fi
exit "$FAIL"
