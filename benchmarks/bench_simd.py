# benchmarks/bench_simd.py
# Benchmark SIMD C++ matmul kernels vs NumPy baseline (Week 4)

import time
import json
from pathlib import Path

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False


def run_simd_bench(size: int = 512, iterations: int = 50, output_dir: str = "results"):
    results = {"benchmark": "simd", "matrix_size": size, "iterations": iterations}

    if HAS_NUMPY:
        A = np.random.randn(size, size).astype("float32")
        B = np.random.randn(size, size).astype("float32")

        start = time.perf_counter()
        for _ in range(iterations):
            _ = A @ B
        numpy_ms = (time.perf_counter() - start) / iterations * 1000
        results["numpy_mean_ms"] = numpy_ms

    # TODO: benchmark lightserve_simd.matmul once compiled
    results["simd_mean_ms"] = None

    Path(output_dir).mkdir(exist_ok=True)
    with open(f"{output_dir}/simd.json", "w") as f:
        json.dump(results, f, indent=2)
    print(results)


if __name__ == "__main__":
    run_simd_bench()
