#!/bin/bash
# Runs the Cloud SQL Auth Proxy (v1) in the foreground, socket mode under
# /cloudsql, for a machine without scripts/cloud-sql-proxy.service. Ctrl+C stops it.
# Usage: bash scripts/db_proxy.sh   (from any directory)

set -e

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTANCE="indie-runners-dev-470411:europe-west10:indie-runners-db"
PROXY_BIN="$ROOT_DIR/cloud-sql-proxy"

# A second v1 proxy on /cloudsql silently takes the socket from the first (#120).
if pgrep -af cloud-sql-proxy | grep -q -- '-dir=/cloudsql'; then
    echo "A proxy is already serving /cloudsql:" >&2
    pgrep -af cloud-sql-proxy | grep -- '-dir=/cloudsql' >&2
    exit 1
fi

if [ ! -f "$PROXY_BIN" ]; then
    echo "Downloading Cloud SQL Auth Proxy to $PROXY_BIN ..."
    wget https://dl.google.com/cloudsql/cloud_sql_proxy.linux.amd64 -O "$PROXY_BIN"
    chmod +x "$PROXY_BIN"
fi

if [ ! -w /cloudsql ]; then
    echo "/cloudsql must exist and be yours: sudo install -d -o \"\$USER\" /cloudsql" >&2
    exit 1
fi

echo "Starting proxy on /cloudsql/$INSTANCE (Ctrl+C to stop)..."
exec "$PROXY_BIN" -dir=/cloudsql -instances="$INSTANCE"
