# cache/result_cache.py
# L1 result cache backed by Redis (Week 6)

import hashlib
import json


class ResultCache:
    """Cache inference results in Redis to avoid redundant computation."""

    def __init__(self, redis_client, ttl: int = 300):
        self.redis = redis_client
        self.ttl = ttl

    def _make_key(self, inputs) -> str:
        raw = json.dumps(inputs, sort_keys=True).encode()
        return "lightserve:result:" + hashlib.sha256(raw).hexdigest()

    def get(self, inputs):
        key = self._make_key(inputs)
        value = self.redis.get(key)
        if value is None:
            return None
        return json.loads(value)

    def set(self, inputs, result) -> None:
        key = self._make_key(inputs)
        self.redis.setex(key, self.ttl, json.dumps(result))

    def invalidate(self, inputs) -> None:
        key = self._make_key(inputs)
        self.redis.delete(key)
