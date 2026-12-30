from data_structures.node import Node


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def _set_first_node(self, node):
        self.tail = node
        self.head = node

    def append(self, node):
        if self.tail is None:
            self._set_first_node(node)
        else:
            self.tail.next = node
            self.tail = node

    def prepend(self, node):
        if self.head is None:
            self._set_first_node(node)
        else:
            node.next = self.head
            self.head = node

    def search(self, data):
        node = self.head
        while node is not None:
            if node.data == data:
                return node
            node = node.next
        return None

    def insert_node_after(self, current_node, new_node):
        if self.head is None:
            self._set_first_node(new_node)
        else:
            new_node.next = current_node.next
            current_node.next = new_node
        if self.tail is current_node:
            self.tail = new_node

    def insert_after(self, current_item, new_item):
        node = self.search(current_item)
        if node is None:
            return
        else:
            new_node = Node(new_item)
            self.insert_node_after(node, new_node)

    def remove_node_after(self, current_node):
        node_to_remove = current_node.next
        if node_to_remove is None:
            return
        else:
            if node_to_remove.next is None:
                self.tail = current_node
            current_node.next = node_to_remove.next

    def remove_first(self):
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
        return head.data

    def remove_node(self, node):
        if node is None:
            return
        if self.head is node:
            self.head = node.next
            if self.head is None:
                self.tail = None
        else:
            previous = self.head
            while previous is not None and previous.next is not node:
                previous = previous.next
            if previous is not None:
                self.remove_node_after(previous)

    def remove_item(self, item_to_remove):
        node = self.search(item_to_remove)
        if node is None:
            return
        self.remove_node(node)

    def size(self):
        length = 0
        node = self.head
        while node is not None:
            length += 1
            node = node.next
        return length

    def peek_first(self):
        if self.head is None:
            return None
        return self.head.data

    def is_empty(self):
        return self.head is None
