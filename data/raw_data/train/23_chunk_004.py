list1 = [1, 2, 4]
list2 = [1, 3, 4]

def create_linked_list(lst):
    head = Linkedlist(lst[0])
    new = head
    for i in lst[1:]:
        new.next = Linkedlist(i)
        new = new.next
    return head 

a = create_linked_list(list1)
b = create_linked_list(list2)

## Using sinle pass with o(n) , checkng until the linked list exist and move if smaller we add to dummy and increment the dummy to match the curretn

dummy = Linkedlist(0)

cur = dummy 

while a and b :
    if a.val<b.val:
        cur.next = a 
        a =a.next 

    else:
        cur.next = b 
        b = b.next 

    cur = cur.next 

cur.next = a or b 

print_linkedlist(dummy.next)

# using merge sort , will be efficient when the inital lists are also not sorted 

def merge_sort(a):

    if not a or not a.next:
        return a

    left = a 
    right = a.next

    while right and  right.next:
        left = left.next 
        right = right.next.next 

    mid = left.next # we stop before mid elem so using left.next 

    left.next = None # first a 

    left_half = merge_sort(a) 
    right_half = merge_sort(mid)

    dummy = Linkedlist(0)
    cur = dummy

    while left_half and right_half:
        if left_half.val < right_half.val:
            cur.next = left_half
            left_half = left_half.next 
        else:
            cur.next = right_half
            right_half = right_half.next 

        cur = cur.next 

    # adding remaining 
    cur.next = left_half or right_half # what ever are there we just add them 

    return dummy.next

final = merge_sort(a)

print_linkedlist(final)
