#!/usr/bin/env bash
set -euo pipefail

echo "[iac] Simulating generic IaC deployment..."
start_ts=$(date +%s)

# Placeholder: terraform init && terraform apply -auto-approve
sleep 3

end_ts=$(date +%s)
duration=$((end_ts - start_ts))
echo "[iac] Elapsed time (simulated): ${duration}s"
