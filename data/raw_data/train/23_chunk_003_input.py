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


def reverse_linked_list(head):
    previous = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node
    return previous


def middle_node(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def is_palindrome(head):
    second_half = reverse_linked_list(middle_node(head))
    first_half = head
    while second_half:
        if first_half.val != second_half.val:
            print('Not Palindrome')
            return False
        first_half = first_half.next
        second_half = second_half.next
    return True


head = create_linked_list([1, 2, 3, 4])
print_linked_list(reverse_linked_list(head))
palindrome_head = create_linked_list([1, 2, 2, 1, 3])
print_linked_list(palindrome_head)
print(middle_node(palindrome_head))
is_palindrome(palindrome_head)
