class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class DoublyListNode:
    def __init__(self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

def build_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head

def print_linked_list(head):
    current = head
    while current:
        print(f'Current Node is {current} with value {current.val}')
        current = current.next

# Basic linked list construction and traversal
node3 = ListNode(3)
node2 = ListNode(2, node3)
head = ListNode(1, node2)
print(head.val)
print(node2.next.val)
print(head.next.next.val)
print_linked_list(head)

# Doubly linked list construction
n3 = DoublyListNode(3)
n2 = DoublyListNode(2)
h = DoublyListNode(1)
h.next = n2
n2.next = n3
n2.prev = h
n3.prev = n2

# Remove nth node from end using length calculation
def remove_nth_from_end(head, k):
    length = sum(1 for _ in iter(lambda: None, head))  # dummy — use explicit traversal

    # compute length
    length = 0
    cur = head
    while cur:
        length += 1
        cur = cur.next

    remove_idx = length - k
    if remove_idx == 0:
        return head.next

    cur = head
    for _ in range(remove_idx - 1):
        cur = cur.next
    cur.next = cur.next.next
    return head

head = build_linked_list([1, 2, 3, 4, 5])
head = remove_nth_from_end(head, 5)
print_linked_list(head)

# Remove nth from end using fast/slow two-pointer approach
def remove_nth_two_pointer(head, k):
    dummy = ListNode(0, head)
    left = dummy
    right = dummy.next
    for _ in range(k):
        right = right.next
    while left and right:
        left = left.next
        right = right.next
    left.next = left.next.next
    return dummy.next

head = build_linked_list([1, 2, 3, 4, 5])
print_linked_list(remove_nth_two_pointer(head, 2))

# Reverse a linked list in-place
def reverse_linked_list(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

head = build_linked_list([1, 2, 3, 4])
print_linked_list(reverse_linked_list(head))

# Check palindrome: find middle, reverse second half, compare
def is_palindrome(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second = reverse_linked_list(slow)
    first = head
    while second:
        if first.val != second.val:
            print('Not Palindrome')
            return
        first = first.next
        second = second.next

head = build_linked_list([1, 2, 2, 1, 3])
is_palindrome(head)

# Merge two sorted linked lists
def merge_sorted(l1, l2):
    dummy = ListNode(0)
    cur = dummy
    while l1 and l2:
        if l1.val < l2.val:
            cur.next = l1
            l1 = l1.next
        else:
            cur.next = l2
            l2 = l2.next
        cur = cur.next
    cur.next = l1 or l2
    return dummy.next

a = build_linked_list([1, 2, 4])
b = build_linked_list([1, 3, 4])
print_linked_list(merge_sorted(a, b))

# Sort linked list using merge sort
def merge_sort_list(head):
    if not head or not head.next:
        return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None
    left = merge_sort_list(head)
    right = merge_sort_list(mid)
    dummy = ListNode(0)
    cur = dummy
    while left and right:
        if left.val < right.val:
            cur.next = left
            left = left.next
        else:
            cur.next = right
            right = right.next
        cur = cur.next
    cur.next = left or right
    return dummy.next

# Detect cycle using Floyd's algorithm
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Find cycle entry point
def find_cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            probe = head
            while probe != slow:
                probe = probe.next
                slow = slow.next
            return slow
    return None

# Reorder list: interleave first and reversed second halves
def reorder_list(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    mid = slow.next
    slow.next = None
    second = reverse_linked_list(mid)
    dummy = ListNode(0)
    it = dummy
    while second:
        it.next = head
        head = head.next
        it = it.next
        it.next = second
        second = second.next
        it = it.next
    if head:
        it.next = head
    return dummy.next

head = build_linked_list([1, 2, 3, 4])
print_linked_list(reorder_list(head))

# Deep copy linked list with random pointers using a hashmap
class RandomNode:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

def copy_random_list(head):
    node_map = {}
    cur = head
    while cur:
        node_map[cur] = RandomNode(cur.val)
        cur = cur.next
    cur = head
    while cur:
        if cur.next:
            node_map[cur].next = node_map[cur.next]
        if cur.random:
            node_map[cur].random = node_map[cur.random]
        cur = cur.next
    return node_map.get(head)

# Add two numbers represented as reversed linked lists
def add_two_numbers(l1, l2):
    carry = 0
    dummy = ListNode(0)
    cur = dummy
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        total = v1 + v2 + carry
        carry, digit = divmod(total, 10)
        cur.next = ListNode(digit)
        cur = cur.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next

l1 = build_linked_list([2, 4, 3])
l2 = build_linked_list([5, 6, 4])
print_linked_list(add_two_numbers(l1, l2))

l1 = build_linked_list([9, 9])
l2 = build_linked_list([1])
print_linked_list(add_two_numbers(l1, l2))

# Doubly linked list with sentinel head and tail
class DLLNode:
    def __init__(self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class DoublyLinkedList:
    def __init__(self):
        self.head = DLLNode(-10)
        self.tail = DLLNode(10)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.node_map = {-10: self.head, 10: self.tail}

    def insert(self, val):
        prev_node = self.tail.prev
        new_node = DLLNode(val)
        self.node_map[val] = new_node
        prev_node.next = new_node
        new_node.prev = prev_node
        new_node.next = self.tail
        self.tail.prev = new_node

    def remove(self, val):
        node = self.node_map[val]
        p, n = node.prev, node.next
        if p:
            p.next = n
        if n:
            n.prev = p

dll = DoublyLinkedList()
dll.insert(25)
dll.remove(-10)
