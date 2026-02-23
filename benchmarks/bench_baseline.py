# benchmarks/bench_baseline.py
# Baseline inference throughput benchmark (no optimisations)

import time
import json
from pathlib import Path


def run_baseline(num_requests: int = 100, output_dir: str = "results"):
    latencies = []
    for _ in range(num_requests):
        start = time.perf_counter()
        # TODO: run baseline engine inference
        time.sleep(0)  # placeholder
        latencies.append((time.perf_counter() - start) * 1000)

    results = {
        "benchmark": "baseline",
        "num_requests": num_requests,
        "mean_latency_ms": sum(latencies) / len(latencies),
        "p99_latency_ms": sorted(latencies)[int(0.99 * len(latencies))],
        "throughput_rps": num_requests / (sum(latencies) / 1000),
    }
    Path(output_dir).mkdir(exist_ok=True)
    with open(f"{output_dir}/baseline.json", "w") as f:
        json.dump(results, f, indent=2)
    print(results)


if __name__ == "__main__":
    run_baseline()
