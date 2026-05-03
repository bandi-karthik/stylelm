l1 = [2, 4, 3]
l2 = [5, 6, 4]

# 342 + 564 = 807 , reverse is 7 0 8

l1 = create_linked_list(l1)
l2 = create_linked_list(l2)
l1_re = reverse_ll(l1)
l2_re = reverse_ll(l2)

def ll_str(l):
    st = ''
    current = l
    while current:
        st =st + str(current.val)

        current = current.next

    return st 

first = ll_str(l1_re)
second = ll_str(l2_re)

final = str(int(first)+int(second))

head = Linkedlist(int(final[0]))

new = head 
for i in final[1:]:
    new.next = Linkedlist(int(i))
    new =new.next 

head = reverse_ll(head)

print_linkedlist(head)

print_linkedlist(head)

# The above works but it has somany pases , but works at o(n)

l1 = [9,9]
l2 = [1]

l1 = create_linked_list(l1)
l2 = create_linked_list(l2)

carry = 0 
dummy = Linkedlist(0)
new = dummy
while l1 or l2 or carry :

    val1 = l1.val if l1 else 0
    val2 = l2.val if l2 else 0 

    total = val1+val2 +carry 

    carry = total // 10 
    new_digit = total % 10 

    new.next = Linkedlist(new_digit)

    new = new.next

    l1 = l1.next if l1 else None 
    l2 = l2.next if l2 else None 


print_linkedlist(dummy.next)

def check_cycle(head):
    slow = head 
    fast = head 
    d = {}
    while fast and fast.next :
        slow = slow.next 
        fast = fast.next.next

        if slow == fast:
            point = head 
            while point!=slow:
                point = point.next 
                slow = slow.next

            return slow
        
    return False

a = [3, 2, 0, -4]

head = create_linked_list(a)

check_cycle(head)
