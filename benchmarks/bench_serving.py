# benchmarks/bench_serving.py
# End-to-end serving throughput benchmark (Week 5+)

import time
import json
import urllib.request
from pathlib import Path


def run_serving_bench(
    host: str = "http://localhost:8080",
    num_requests: int = 200,
    output_dir: str = "results",
):
    latencies = []
    errors = 0
    for _ in range(num_requests):
        payload = b'{"input": "benchmark"}'
        req = urllib.request.Request(
            f"{host}/infer",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                resp.read()
        except Exception:
            errors += 1
            continue
        latencies.append((time.perf_counter() - start) * 1000)

    results = {
        "benchmark": "serving",
        "num_requests": num_requests,
        "errors": errors,
        "mean_latency_ms": sum(latencies) / len(latencies) if latencies else None,
        "p99_latency_ms": (
            sorted(latencies)[int(0.99 * len(latencies))] if latencies else None
        ),
        "throughput_rps": (
            len(latencies) / (sum(latencies) / 1000) if latencies else None
        ),
    }
    Path(output_dir).mkdir(exist_ok=True)
    with open(f"{output_dir}/serving.json", "w") as f:
        json.dump(results, f, indent=2)
    print(results)


if __name__ == "__main__":
    run_serving_bench()
