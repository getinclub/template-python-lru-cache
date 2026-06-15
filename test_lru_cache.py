"""Pytest suite for LRUCache — runs in GitHub Actions CI."""

from lru_cache import LRUCache


def test_put_and_get_basic():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("b") == 2


def test_get_missing():
    cache = LRUCache(2)
    assert cache.get("missing") == -1


def test_get_promotes_to_mru():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    assert cache.get("a") == 1
    assert cache.get("b") == -1
    assert cache.get("c") == 3


def test_update_existing_key():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)
    assert cache.get("a") == 10
    assert len(cache.cache) == 2
    assert cache.get("b") == 2


def test_eviction_at_capacity():
    cache = LRUCache(3)
    cache.put("one", 1)
    cache.put("two", 2)
    cache.put("three", 3)
    cache.put("four", 4)
    assert cache.get("one") == -1
    assert cache.get("two") == 2
    assert cache.get("three") == 3
    assert cache.get("four") == 4


def test_recommendation_api_sequence():
    cache = LRUCache(3)
    cache.put("Stranger Things", {"title": "Stranger Things"})
    cache.put("The Office", {"title": "The Office"})
    cache.put("Breaking Bad", {"title": "Breaking Bad"})
    cache.put("Friends", {"title": "Friends"})

    assert cache.get("Stranger Things") == -1
    assert cache.get("The Office") == {"title": "The Office"}
    assert cache.get("Breaking Bad") == {"title": "Breaking Bad"}
    assert cache.get("Friends") == {"title": "Friends"}


def test_lru_order_after_mixed_ops():
    cache = LRUCache(3)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    cache.get("a")
    cache.put("d", 4)
    assert cache.order_mru_to_lru() == ["d", "a", "c"]
    assert cache.get("b") == -1


def test_capacity_one():
    cache = LRUCache(1)
    cache.put("only", 1)
    assert cache.get("only") == 1
    cache.put("new", 2)
    assert cache.get("only") == -1
    assert cache.get("new") == 2


def test_empty_cache_get():
    cache = LRUCache(2)
    assert cache.get("anything") == -1
