# benchmarks/bench_quantize.py
# Benchmark INT8 / INT4 quantised model (Week 2)

import time
import json
from pathlib import Path


def run_quantize_bench(num_requests: int = 100, output_dir: str = "results"):
    latencies = []
    for _ in range(num_requests):
        start = time.perf_counter()
        # TODO: run quantised engine inference
        time.sleep(0)  # placeholder
        latencies.append((time.perf_counter() - start) * 1000)

    results = {
        "benchmark": "quantize",
        "num_requests": num_requests,
        "mean_latency_ms": sum(latencies) / len(latencies),
        "p99_latency_ms": sorted(latencies)[int(0.99 * len(latencies))],
    }
    Path(output_dir).mkdir(exist_ok=True)
    with open(f"{output_dir}/quantize.json", "w") as f:
        json.dump(results, f, indent=2)
    print(results)


if __name__ == "__main__":
    run_quantize_bench()
