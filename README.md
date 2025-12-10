# FLuxOps Artifacts

This repository contains example artifacts for the paper:

> FLuxOps: A GitOps-Oriented Control Plane for Federated Learning Infrastructure Automation

The goal is to:
1. Illustrate declarative topology specifications for federated learning (FL).
2. Show how GitOps (ArgoCD) can synchronize these topologies to a Kubernetes cluster.
3. Provide a simple training-aware reconciliation loop and scripts that approximate the evaluation workflows in the paper.

## Structure

- `infra/`: Terraform modules for provisioning cloud infrastructure (simplified AWS example).
- `k8s/`: Kubernetes manifests for FL server, aggregators, and clients.
- `gitops/`: ArgoCD ApplicationSet for deploying topologies from Git.
- `topologies/`: Example FL topologies (small and 50-node hierarchical).
- `controller/`: A simple Python reconciler and policy configuration.
- `experiments/scripts/`: Scripts to approximate manual, generic IaC, and FLuxOps deployments.

> **Note:** These artifacts are a reference implementation and starting point; production deployments will require adaptation to real cloud accounts, security, and FL workloads.
