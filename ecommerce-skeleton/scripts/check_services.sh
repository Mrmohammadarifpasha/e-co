#!/usr/bin/env bash
set -e
echo "Checking services..."
for p in 5001 5002 5003 5004; do
  echo "curl -sS http://localhost:$p/health || true"
  curl -sS http://localhost:$p/health || true
  echo
done
