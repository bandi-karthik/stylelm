def linked_list_to_string(head):
    digits = []
    current = head
    while current:
        digits.append(str(current.val))
        current = current.next
    return ''.join(digits)


def add_numbers_with_conversion(first_head, second_head):
    first_number = int(linked_list_to_string(reverse_ll(first_head)))
    second_number = int(linked_list_to_string(reverse_ll(second_head)))
    total_digits = str(first_number + second_number)
    result = create_linked_list([int(digit) for digit in total_digits])
    return reverse_ll(result)


def add_numbers_digit_by_digit(first_head, second_head):
    carry = 0
    dummy = Linkedlist(0)
    current = dummy

    while first_head or second_head or carry:
        first_value = first_head.val if first_head else 0
        second_value = second_head.val if second_head else 0
        total = first_value + second_value + carry
        carry = total // 10
        current.next = Linkedlist(total % 10)
        current = current.next
        first_head = first_head.next if first_head else None
        second_head = second_head.next if second_head else None

    return dummy.next


def cycle_start_node(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            pointer = head
            while pointer != slow:
                pointer = pointer.next
                slow = slow.next
            return slow
    return False


l1 = create_linked_list([9, 9])
l2 = create_linked_list([1])
print_linkedlist(add_numbers_digit_by_digit(l1, l2))
check_cycle(create_linked_list([3, 2, 0, -4]))
