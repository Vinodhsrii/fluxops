#!/usr/bin/env python3
import time
import yaml
import subprocess
import argparse
from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Topology:
    name: str
    server_count: int
    aggregator_count: int
    client_count: int


def load_policies(path: str) -> Dict[str, Any]:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def load_topology(path: str) -> Topology:
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    spec = data["spec"]
    return Topology(
        name=data["metadata"]["name"],
        server_count=spec["server"]["count"],
        aggregator_count=spec["aggregators"]["count"],
        client_count=spec["clients"]["count"],
    )


def get_k8s_deployment_replicas(name: str, namespace: str) -> int:
    cmd = [
        "kubectl",
        "get",
        "deployment",
        name,
        "-n",
        namespace,
        "-o",
        "jsonpath={.spec.replicas}",
    ]
    try:
        out = subprocess.check_output(cmd, text=True)
        return int(out.strip())
    except Exception:
        return 0


def set_k8s_deployment_replicas(name: str, namespace: str, replicas: int) -> None:
    cmd = [
        "kubectl",
        "scale",
        "deployment",
        name,
        f"--replicas={replicas}",
        "-n",
        namespace,
    ]
    subprocess.check_call(cmd)


def simulate_training_metrics() -> Dict[str, Any]:
    # TODO: Replace this with real metrics from Prometheus or logs.
    # This stub just returns fixed values to illustrate the control loop.
    return {
        "straggler_ratio": 0.1,
        "stalled_rounds": 0,
        "aggregator_cpu": 0.6,
    }


def reconcile(topology: Topology, policies: Dict[str, Any], namespace: str) -> None:
    # Drift-style reconciliation for replica counts (very simplified)
    server_repl = get_k8s_deployment_replicas("fl-server", namespace)
    if server_repl != topology.server_count:
        print(f"[reconcile] Updating fl-server replicas {server_repl} -> {topology.server_count}")
        set_k8s_deployment_replicas("fl-server", namespace, topology.server_count)

    agg_repl = get_k8s_deployment_replicas("fl-aggregator", namespace)
    if agg_repl != topology.aggregator_count:
        print(f"[reconcile] Updating fl-aggregator replicas {agg_repl} -> {topology.aggregator_count}")
        set_k8s_deployment_replicas("fl-aggregator", namespace, topology.aggregator_count)

    client_repl = get_k8s_deployment_replicas("fl-client", namespace)
    if client_repl != topology.client_count:
        print(f"[reconcile] Updating fl-client replicas {client_repl} -> {topology.client_count}")
        set_k8s_deployment_replicas("fl-client", namespace, topology.client_count)

    # Training-aware actions (simplified stub)
    metrics = simulate_training_metrics()
    max_strag = policies["training"]["max_straggler_ratio"]
    max_stalled = policies["training"]["max_stalled_rounds"]

    if metrics["straggler_ratio"] > max_strag:
        # Example: scale up aggregators if too many stragglers
        new_agg_repl = agg_repl + 1
        print(f"[reconcile] High straggler ratio {metrics['straggler_ratio']} > {max_strag}, scaling aggregators to {new_agg_repl}")
        set_k8s_deployment_replicas("fl-aggregator", namespace, new_agg_repl)

    if metrics["stalled_rounds"] > max_stalled:
        # Example: nudge clients by restarting them (here: scale down/up)
        print(f"[reconcile] Stalled rounds {metrics['stalled_rounds']} > {max_stalled}, restarting clients")
        set_k8s_deployment_replicas("fl-client", namespace, 0)
        time.sleep(5)
        set_k8s_deployment_replicas("fl-client", namespace, topology.client_count)


def main():
    parser = argparse.ArgumentParser(description="Simple FLuxOps reconciler demo.")
    parser.add_argument("--topology", required=True, help="Path to FLTopology YAML")
    parser.add_argument("--policies", default="controller/policies.yaml", help="Path to policies YAML")
    parser.add_argument("--namespace", default="fluxops-system", help="Kubernetes namespace")
    args = parser.parse_args()

    policies = load_policies(args.policies)
    topology = load_topology(args.topology)
    interval = policies.get("drift", {}).get("reconcile_interval_seconds", 60)

    print(f"[reconciler] Starting loop for topology={topology.name}, interval={interval}s")
    while True:
        try:
            reconcile(topology, policies, args.namespace)
        except Exception as e:
            print(f"[reconciler] Error during reconcile: {e}")
        time.sleep(interval)


if __name__ == "__main__":
    main()
