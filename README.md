# LightServe

A high-performance model inference server combining a Python core (quantization, operator fusion, KV cache, SIMD kernels) with a Go HTTP/gRPC front-end and Redis-backed result caching.

## Repository layout

```
LightServe/
├── core/           # Python: inference engine, quantization, fusion, SIMD, KV cache
│   └── simd/       # C++ SIMD kernels + pybind11 bindings
├── serving/        # Go: HTTP server, dynamic batcher, request handlers, Prometheus metrics
├── cache/          # Python: Redis result cache + hand-rolled LRU cache
├── benchmarks/     # Benchmark scripts (baseline, quantize, fusion, SIMD, serving)
├── tests/          # pytest unit & integration tests
├── monitoring/     # Prometheus config + Grafana dashboard
├── deploy/         # Dockerfile + Kubernetes manifests
├── notebooks/      # Jupyter notebooks for exploration only
├── results/        # Saved benchmark outputs (JSON/CSV) — gitignored except .gitkeep
├── requirements.txt
├── go.mod
└── README.md
```

## Quick start

```bash
# Python dependencies
pip install -r requirements.txt

# Run tests
pytest tests/

# Run a benchmark
python benchmarks/bench_baseline.py

# Build Go server
cd serving && go build -o lightserve-server .
./lightserve-server

# Docker
docker build -f deploy/Dockerfile -t lightserve:latest .
docker run -p 8080:8080 lightserve:latest
```
