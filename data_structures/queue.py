from data_structures.node import Node

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None

    def _set_first_node(self, node):
        self.tail = node
        self.head = node

    def enqueue(self, task):
        node = Node(task)
        if self.tail is None:
            self._set_first_node(node)
        else:
            self.tail.next = node
            self.tail = node 

    def dequeue(self):
        if self.head is None:
            return
        
        head = self.head
        # dequeuing last node
        if head.next is None:
            self.tail = None
            self.head = None
        else:
            self.head = self.head.next

        head.next = None
        return head

    def peek(self):
        return self.head

    def is_empty(self):
        return self.head is None

    def size(self):
        if self.head is None:
            return 
        length = 0
        node = self.head
        while node is not None:
            length += 1
            node = node.next
        return length
