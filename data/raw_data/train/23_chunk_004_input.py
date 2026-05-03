def merge_two_sorted_lists(left_head, right_head):
    dummy = Linkedlist(0)
    current = dummy

    while left_head and right_head:
        if left_head.val < right_head.val:
            current.next = left_head
            left_head = left_head.next
        else:
            current.next = right_head
            right_head = right_head.next
        current = current.next

    current.next = left_head or right_head
    return dummy.next


def merge_sort_linked_list(head):
    if not head or not head.next:
        return head

    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second_half = slow.next
    slow.next = None
    left_sorted = merge_sort_linked_list(head)
    right_sorted = merge_sort_linked_list(second_half)
    return merge_two_sorted_lists(left_sorted, right_sorted)


def create_linked_list(values):
    head = Linkedlist(values[0])
    current = head
    for value in values[1:]:
        current.next = Linkedlist(value)
        current = current.next
    return head


first_list = create_linked_list([1, 2, 4])
second_list = create_linked_list([1, 3, 4])
merged_head = merge_two_sorted_lists(first_list, second_list)
print_linkedlist(merged_head)
final = merge_sort_linked_list(merged_head)
print_linkedlist(final)
