class ListNode:
    def __init__(self, value=0, next_node=None):
        self.val = value
        self.next = next_node


def create_linked_list(values):
    head = ListNode(values[0])
    current = head
    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next
    return head


def remove_nth_from_end_by_length(head, n):
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next

    remove_position = length - n
    if remove_position == 0:
        return head.next

    current = head
    for _ in range(remove_position - 1):
        current = current.next
    current.next = current.next.next
    return head


def remove_nth_from_end_two_pointers(head, n):
    dummy = ListNode(0, head)
    left = dummy
    right = head
    for _ in range(n):
        right = right.next

    while right is not None:
        left = left.next
        right = right.next
    left.next = left.next.next
    return dummy.next


head = create_linked_list([1, 2, 3, 4, 5])
head = remove_nth_from_end_by_length(head, 5)
head = remove_nth_from_end_two_pointers(head, 2)
print_linked_list(head)
