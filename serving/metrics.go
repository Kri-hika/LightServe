// serving/metrics.go
// Prometheus instrumentation (Week 7)

package main

import (
	"fmt"
	"net/http"
	"sync/atomic"
)

var (
	totalRequests  uint64
	totalLatencyMs uint64
)

// RecordRequest records a completed inference request.
func RecordRequest(latencyMs uint64) {
	atomic.AddUint64(&totalRequests, 1)
	atomic.AddUint64(&totalLatencyMs, latencyMs)
}

// HandleMetrics exposes a minimal Prometheus-compatible /metrics endpoint.
func HandleMetrics(w http.ResponseWriter, r *http.Request) {
	reqs := atomic.LoadUint64(&totalRequests)
	latency := atomic.LoadUint64(&totalLatencyMs)
	fmt.Fprintf(w,
		"# HELP lightserve_requests_total Total inference requests\n"+
			"# TYPE lightserve_requests_total counter\n"+
			"lightserve_requests_total %d\n\n"+
			"# HELP lightserve_latency_ms_total Cumulative inference latency in ms\n"+
			"# TYPE lightserve_latency_ms_total counter\n"+
			"lightserve_latency_ms_total %d\n",
		reqs, latency,
	)
}
