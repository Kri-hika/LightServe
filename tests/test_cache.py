# tests/test_cache.py
# Unit tests for the LRU cache

from cache.lru_cache import LRUCache


def test_put_and_get():
    cache = LRUCache(capacity=3)
    cache.put("a", 1)
    assert cache.get("a") == 1


def test_miss_returns_none():
    cache = LRUCache(capacity=3)
    assert cache.get("missing") is None


def test_evicts_least_recently_used():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)  # should evict "a"
    assert cache.get("a") is None
    assert cache.get("b") == 2
    assert cache.get("c") == 3


def test_access_refreshes_lru_order():
    cache = LRUCache(capacity=2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")      # refresh "a"
    cache.put("c", 3)   # should evict "b", not "a"
    assert cache.get("a") == 1
    assert cache.get("b") is None


def test_capacity():
    cache = LRUCache(capacity=5)
    for i in range(10):
        cache.put(str(i), i)
    assert len(cache) == 5
