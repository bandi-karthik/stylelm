class ListNode:
    def __init__(self, value=0, next_node=None):
        self.val = value
        self.next = next_node


class DoublyListNode:
    def __init__(self, value=0, next_node=None, previous_node=None):
        self.val = value
        self.next = next_node
        self.prev = previous_node


def print_linked_list(head):
    current = head
    while current is not None:
        print(f'Current Node is {current} with value {current.val}')
        current = current.next


def build_sample_singly_linked_list():
    third_node = ListNode(3)
    second_node = ListNode(2, third_node)
    return ListNode(1, second_node), second_node, third_node


def build_sample_doubly_linked_list():
    head = DoublyListNode(1)
    second = DoublyListNode(2)
    third = DoublyListNode(3)
    head.next = second
    second.prev = head
    second.next = third
    third.prev = second
    return head


head, second_node, third_node = build_sample_singly_linked_list()
print(head.val)
print(second_node.next.val)
print(head.next.next.val)
print_linked_list(head)
doubly_head = build_sample_doubly_linked_list()
