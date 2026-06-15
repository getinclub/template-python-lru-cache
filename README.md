# Challenge: Fix the Recommendation Cache (LRU)

Welcome to your GetIn Club Sandbox!

## System Alert: `DB_THROTTLE_WARNING`

The Recommendation API is hitting database rate limits. Users refreshing their **Top Picks** are triggering redundant, heavy DB queries.

**Fix:** Implement an LRU (Least Recently Used) cache to serve the last *N* requests instantly and evict the oldest when full.

## The Task

Complete the `LRUCache` class in `lru_cache.py`.

### Rules

1. `get(key)` must return the value in **O(1)** time and mark the entry as most recently used.
2. `put(key, value)` must add or update an entry in **O(1)** time. When capacity is exceeded, evict the least recently used entry.
3. Use the provided **HashMap** (`self.cache`) for O(1) lookups and the **Doubly Linked List** (dummy head/tail + helpers) for O(1) reordering.
4. Do **not** use `functools.lru_cache`, `OrderedDict.move_to_end`, or other built-in eviction shortcuts — wire the HashMap to the DLL yourself.

### Provided for you

- `Node` class
- `_remove(node)` and `_add_to_head(node)` helpers
- Dummy `head` and `tail` nodes already linked

### Example (capacity = 3)

```
put("Stranger Things") → put("The Office") → put("Breaking Bad") → put("Friends")
→ "Stranger Things" is evicted (LRU)
→ get("The Office") still returns a cache hit
```

## Your Workflow

1. Open `lru_cache.py` and implement `get()` and `put()`.
2. Run tests locally: `pip install -r requirements.txt && pytest -v`
3. Commit, push to a branch, and open a Pull Request against `main`.

Our automated CI pipeline will grade your Pull Request instantly!
