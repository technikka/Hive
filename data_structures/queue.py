from data_structures.node import Node
from data_structures.singly_linked_list import SinglyLinkedList


class Queue:
    def __init__(self):
        self.list = SinglyLinkedList()

    def enqueue(self, task):
        self.list.append(Node(task))

    def dequeue(self):
        return self.list.remove_first()

    def peek(self):
        return self.list.peek_first()

    def is_empty(self):
        return self.list.is_empty()

    def size(self):
        return self.list.size()
