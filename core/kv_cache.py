# core/kv_cache.py
# KV cache for transformer inference (Week 6)


class KVCache:
    """Manages key-value cache for autoregressive transformer inference."""

    def __init__(self, max_seq_len: int, num_layers: int, num_heads: int, head_dim: int):
        self.max_seq_len = max_seq_len
        self.num_layers = num_layers
        self.num_heads = num_heads
        self.head_dim = head_dim
        self.cache = {}

    def store(self, layer: int, keys, values, position: int):
        raise NotImplementedError

    def retrieve(self, layer: int, position: int):
        raise NotImplementedError

    def clear(self):
        self.cache.clear()
