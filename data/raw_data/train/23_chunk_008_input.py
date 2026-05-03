class DoublyNode:
    def __init__(self, value, next_node=None, previous_node=None):
        self.val = value
        self.next = next_node
        self.prev = previous_node


def print_doubly_linked_list(head):
    current = head
    while current:
        print(f'val, next, prev = {(current, current.val, current.next, current.prev)}')
        current = current.next


class DoublyLinkedListWithMap:
    def __init__(self):
        self.head = DoublyNode(-10)
        self.tail = DoublyNode(10)
        self.nodes = {-10: self.head, 10: self.tail}
        self.head.next = self.tail
        self.tail.prev = self.head

    def insert_before_tail(self, value):
        previous_node = self.tail.prev
        new_node = DoublyNode(value)
        self.nodes[value] = new_node
        previous_node.next = new_node
        new_node.prev = previous_node
        new_node.next = self.tail
        self.tail.prev = new_node

    def remove(self, value):
        node = self.nodes[value]
        previous_node = node.prev
        next_node = node.next
        if previous_node:
            previous_node.next = next_node
        if next_node:
            next_node.prev = previous_node


linked_list = DoublyLinkedListWithMap()
print_doubly_linked_list(linked_list.head)
linked_list.insert_before_tail(25)
print_doubly_linked_list(linked_list.head)
linked_list.remove(-10)
print_doubly_linked_list(linked_list.head)
