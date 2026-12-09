#!/bin/bash
cd "$(dirname "$0")"
PORT=8888

if lsof -ti:"$PORT" >/dev/null 2>&1; then
  echo "Server already running on port $PORT"
else
  echo "Starting local server on http://127.0.0.1:$PORT/"
  python3 scripts/dev-server.py &
  sleep 1
fi

open "http://127.0.0.1:$PORT/"
echo ""
echo "Site opened in your browser."
echo "Keep this window open while you preview the site."
echo "Press Ctrl+C to stop the server when finished."
wait