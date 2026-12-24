#!/usr/bin/env bash
# Start the local GIS and provenance companion inspector on a free port.
set -euo pipefail
cd "$(dirname "$0")"
python3 src/generate_sample_data.py >/dev/null
python3 src/companion.py >/dev/null
python3 src/build_inspector.py
PORT="${PORT:-$(python3 -c 'import socket; s=socket.socket(); s.bind(("127.0.0.1",0)); print(s.getsockname()[1]); s.close()')}"
nohup python3 -m http.server "$PORT" --bind 127.0.0.1 --directory inspector > .inspector.log 2>&1 &
echo $! > .inspector.pid
echo "$PORT" > .inspector.port
sleep 1
echo "Inspector running at http://127.0.0.1:${PORT}/ (pid $(cat .inspector.pid))"
