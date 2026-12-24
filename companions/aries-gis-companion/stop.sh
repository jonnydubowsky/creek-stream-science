#!/usr/bin/env bash
# Stop the local inspector started by start.sh.
cd "$(dirname "$0")"
if [ -f .inspector.pid ]; then
  PID="$(cat .inspector.pid)"
  if kill "$PID" 2>/dev/null; then echo "Stopped inspector (pid $PID)"; else echo "Inspector was not running (pid $PID)"; fi
  rm -f .inspector.pid .inspector.port
else
  echo "No inspector pid file; nothing to stop"
fi
