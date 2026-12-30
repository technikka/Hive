from data_structures.node import Node
from data_structures.singly_linked_list import SinglyLinkedList


class HashTable:
    def __init__(self):
        # Simulate a fixed-size array to practice hash table capacity management.
        self.buckets = [None] * 10

    # Python's hash() invokes the object's __hash__() method.
    # For tuples, it hashes each element and combines the results
    # using arithmetic and bitwise operations into a single signed integer.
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
            # initialize new list
            self.buckets[bucket_index] = SinglyLinkedList()

        existing_node = self._search(self.buckets[bucket_index], key)
        if existing_node is not None:
            existing_node.data = (key, value)
            return

        self.buckets[bucket_index].append(Node((key, value)))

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

    def size(self):
        count = 0
        for bucket in self.buckets:
            if bucket is not None:
                count += bucket.size()
        return count
