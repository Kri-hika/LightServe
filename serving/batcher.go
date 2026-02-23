// serving/batcher.go
// Dynamic batching logic (Week 5)

package main

import (
	"sync"
	"time"
)

// Request represents a single inference request waiting to be batched.
type Request struct {
	Input    []byte
	Response chan []byte
}

// DynamicBatcher collects individual requests and dispatches them as a batch.
type DynamicBatcher struct {
	mu          sync.Mutex
	queue       []*Request
	maxBatch    int
	maxWait     time.Duration
	dispatchFn  func(batch []*Request)
}

// NewDynamicBatcher creates a batcher with the given constraints.
func NewDynamicBatcher(maxBatch int, maxWait time.Duration, dispatchFn func([]*Request)) *DynamicBatcher {
	b := &DynamicBatcher{
		maxBatch:   maxBatch,
		maxWait:    maxWait,
		dispatchFn: dispatchFn,
	}
	go b.loop()
	return b
}

// Add enqueues a request and returns its response channel.
func (b *DynamicBatcher) Add(input []byte) <-chan []byte {
	req := &Request{Input: input, Response: make(chan []byte, 1)}
	b.mu.Lock()
	b.queue = append(b.queue, req)
	b.mu.Unlock()
	return req.Response
}

func (b *DynamicBatcher) loop() {
	ticker := time.NewTicker(b.maxWait)
	defer ticker.Stop()
	for range ticker.C {
		b.mu.Lock()
		if len(b.queue) == 0 {
			b.mu.Unlock()
			continue
		}
		batch := b.queue
		b.queue = nil
		b.mu.Unlock()
		b.dispatchFn(batch)
	}
}
