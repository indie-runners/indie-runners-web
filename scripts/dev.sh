#!/bin/bash
# Launch the app locally on :8000. The database is reached through the
# Cloud SQL proxy's socket under /cloudsql, shared with the scraper repo and
# kept up by scripts/cloud-sql-proxy.service (#117, #120). This script never
# starts or stops that proxy.
# Usage: bash scripts/dev.sh

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

SOCKET="/cloudsql/indie-runners-dev-470411:europe-west10:indie-runners-db/.s.PGSQL.5432"
if [ ! -S "$SOCKET" ]; then
    echo "No Cloud SQL proxy socket at $SOCKET." >&2
    echo "Start it:  systemctl --user start cloud-sql-proxy" >&2
    echo "  (not installed: bash scripts/db_proxy.sh; ARCHITECTURE.md § Local development)" >&2
    exit 1
fi

echo "Starting uvicorn on http://localhost:8000 ..."
echo ""
exec uvicorn app.main:app --reload --port 8000
