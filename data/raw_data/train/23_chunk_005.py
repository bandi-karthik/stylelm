class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def hasCycle(head: ListNode) -> bool:
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        

        if slow == fast:
            return True 
            

    return False

a = [1, 2, 3, 4]

# 1 ,4 ,2,3 , 1st then last, 2nd and last to 2nd

l = create_linked_list(a)

left = l 
right = l.next 

while right and right.next:
    left = left.next 
    right = right.next.next 

mid = left.next
left.next = None 

first_half = l 
second_half = mid 

def reverse_ll(second):

    prev = None 
    cur = second 
    while cur :
        next_node = cur.next 
        cur.next = prev 

        prev = cur 
        cur = next_node

    return prev 

new_second = reverse_ll(second_half)

print_linkedlist(first_half)
print('')
print_linkedlist(new_second)

dummy = Linkedlist(0)
iter = dummy
while new_second :
    iter.next = first_half
    first_half = first_half.next 
    iter = iter.next

    iter.next = new_second
    new_second  = new_second.next 
    iter = iter.next 

if first_half:
    iter.next = first_half

print_linkedlist(dummy.next)
