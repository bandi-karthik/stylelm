class ListNode:
    def __init__(self, value):
        self.val = value
        self.next = None


def has_cycle(head):
    slow_pointer = head
    fast_pointer = head
    while fast_pointer and fast_pointer.next:
        slow_pointer = slow_pointer.next
        fast_pointer = fast_pointer.next.next
        if slow_pointer == fast_pointer:
            return True
    return False


def reverse_linked_list(head):
    previous = None
    current = head
    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def reorder_linked_list(head):
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second_half = reverse_linked_list(slow.next)
    slow.next = None
    first_half = head
    dummy = Linkedlist(0)
    current = dummy

    while second_half:
        current.next = first_half
        first_half = first_half.next
        current = current.next
        current.next = second_half
        second_half = second_half.next
        current = current.next

    if first_half:
        current.next = first_half
    return dummy.next


head = create_linked_list([1, 2, 3, 4])
reordered = reorder_linked_list(head)
print_linkedlist(reordered)
