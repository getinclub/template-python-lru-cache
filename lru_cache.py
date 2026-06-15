"""LRU Cache — HashMap + Doubly Linked List (Book vs Prod micro-sim)."""


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> Node

        # Dummy head and tail for the doubly linked list
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_head(self, node: Node) -> None:
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def order_mru_to_lru(self) -> list:
        """Return cache keys from most-recently-used to least-recently-used."""
        keys = []
        node = self.head.next
        while node and node is not self.tail:
            keys.append(node.key)
            node = node.next
        return keys

    def get(self, key):
        # TODO: If key exists in cache:
        # 1. Remove it from its current position in the DLL
        # 2. Add it to the head (MRU)
        # 3. Return its value
        # Return -1 if not found
        return -1

    def put(self, key, value) -> None:
        # TODO: If key exists, update value and move to head.
        # If not, create new Node, add to cache, and add to head.
        # If cache size exceeds capacity, evict the LRU node
        # (the one right before tail) from both cache and DLL.
        pass
