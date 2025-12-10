#!/usr/bin/env bash
set -euo pipefail

echo "[manual] Simulating manual provisioning..."
start_ts=$(date +%s)

# Placeholder for manual steps (CLI calls, console actions, etc.)
sleep 5

end_ts=$(date +%s)
duration=$((end_ts - start_ts))
echo "[manual] Elapsed time (simulated): ${duration}s"
