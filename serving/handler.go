// serving/handler.go
// Request handlers for the LightServe HTTP server

package main

import (
	"io"
	"net/http"
)

// HandleInfer handles POST /infer requests.
func HandleInfer(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	body, err := io.ReadAll(r.Body)
	if err != nil {
		http.Error(w, "failed to read body", http.StatusBadRequest)
		return
	}
	defer r.Body.Close()

	// TODO: forward to batcher / engine
	_ = body
	w.WriteHeader(http.StatusOK)
	w.Write([]byte(`{"status":"ok"}`))
}
