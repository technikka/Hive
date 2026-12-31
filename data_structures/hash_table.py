from data_structures.node import Node
from data_structures.singly_linked_list import SinglyLinkedList


class HashTable:
    LOAD_FACTOR_THRESHOLD = 0.75
    RESIZING_MULTIPLIER = 2
    INITIAL_BUCKET_COUNT = 10

    def __init__(self):
        # Simulate a fixed-size array to practice hash table capacity management.
        # Each bucket is either None or a singly linked list (chain).
        # Each node stores a (key, value) tuple in node.data:
        #   node.data[0] = key
        #   node.data[1] = value
        self.buckets = [None] * self.INITIAL_BUCKET_COUNT
        self.size = 0

    def resize(self):
        old_buckets = self.buckets
        new_size = len(old_buckets) * self.RESIZING_MULTIPLIER
        self.buckets = [None] * new_size
        self.size = 0
        self._rehash(old_buckets)

    def _rehash(self, old_buckets):
        for bucket in old_buckets:
            if bucket is None:
                continue
            node = bucket.head
            while node is not None:
                self.insert(node.data[0], node.data[1])
                node = node.next

    def _load_factor(self):
        return self.size / len(self.buckets)

    # Python's hash() invokes the object's __hash__() method.
    # Modulo maps that integer to a valid bucket index.
    def _get_bucket_index(self, key):
        hash_code = hash(key)
        return hash_code % len(self.buckets)

    # Returns the chain
    def _get_bucket(self, key):
        return self.buckets[self._get_bucket_index(key)]

    def insert(self, key, value):
        bucket_index = self._get_bucket_index(key)
        if self.buckets[bucket_index] is None:
            # Initialize new list
            self.buckets[bucket_index] = SinglyLinkedList()

        existing_node = self._search(self.buckets[bucket_index], key)
        if existing_node is not None:
            existing_node.data = (key, value)
            return

        self.buckets[bucket_index].append(Node((key, value)))
        self.size += 1

        # Resize if the load factor reaches the threshold.
        if self._load_factor() >= self.LOAD_FACTOR_THRESHOLD:
            self.resize()

    # LinkedList.search() compares entire data objects rather than individual keys.
    def _search(self, chain, key):
        node = chain.head
        while node is not None:
            if node.data[0] == key:
                return node
            node = node.next
        return None

    def contains(self, key):
        chain = self._get_bucket(key)
        if chain and self._search(chain, key):
            return True

        return False

    def get(self, key):
        chain = self._get_bucket(key)
        if chain is None:
            return
        node = self._search(chain, key)
        if chain and node:
            return node.data[1]

    def remove(self, key):
        chain = self._get_bucket(key)
        if chain is None:
            return
        node = self._search(chain, key)
        if chain and node:
            chain.remove_node(node)
            self.size -= 1
