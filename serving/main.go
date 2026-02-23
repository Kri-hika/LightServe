// serving/main.go
// Entry point for the LightServe HTTP/gRPC inference server

package main

import (
	"log"
	"net/http"
)

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("/infer", HandleInfer)
	mux.HandleFunc("/metrics", HandleMetrics)

	log.Println("LightServe starting on :8080")
	if err := http.ListenAndServe(":8080", mux); err != nil {
		log.Fatalf("server error: %v", err)
	}
}
