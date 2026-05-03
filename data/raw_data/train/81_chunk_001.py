# Linked list is the cloection of nodes , where each node carries a bit of information and address of next node 
# .next points to the next element 
# .val return the current node value

class Linkedlist():

    def __init__(self,val=0,next=None):
        self.val = val 
        self.next = next

# Head -> Node 2 -> Node 3 

Node3 = Linkedlist(3)
Node2 = Linkedlist(2,Node3)
head = Linkedlist(1,Node2)

# accesing the linked list , prinitng values from it 

print(head.val)
print(Node2.next.val)
print(head.next.next.val)

def print_linkedlist(head):

    current = head 

    while current is not None:
        print(f'Current Node is {current} with value {current.val}')

        current = current.next 

print_linkedlist(head)

# doubly linked list , where we have prev for a node as well, it is that we can traverse in the backwards as well

class doubly_LL():

    def __init__(self,val,next=None,prev=None):
        self.val = val 
        self.next = next
        self.prev = prev

node3 = doubly_LL(3)
node2 = doubly_LL(2)
head=doubly_LL(1)

# next pointers 

node2.next = node3
head.next = node2 

# prev pointers 

node2.prev = head 
node3.head = node2 

# head <-> node2 <-> node3

# [1,2,3,4,5], k =2 
# [1,2,3,5]

class singlepointer():

    def __init__(self,val=0,next=None):
        self.val = val 
        self.next = next 

he = [1,2,3,4,5] 

head_item = he[0]

head = singlepointer(head_item)
cur = head

for i in he[1:]:
    cur.next = singlepointer(i)
    cur =cur.next

print_linkedlist(head)

len = 0
k =5


current = head 
if current:
    len = len +1
while current.next is not None:
        len = len+1 
        current = current.next

remove = len-k

if remove == 0:
     head = head.next 

else:
     

    current = head 
    new_len = 0
    if current:
        new_len = new_len + 1 

        while current.next is not None:

            if new_len == remove:
                current.next = current.next.next

            current = current.next

            new_len = new_len+1

print_linkedlist(head)

dummy = singlepointer(0,head)

# 1 2 3 4 5

left = dummy 
right = dummy.next 

for i in range(k): # k =2 
    right = right.next # right at 3 

while left is not None and right is not None:
    left = left.next # 1 , 2
    right = right.next # 4 , 5
left.next = left.next.next 

print_linkedlist(head)

a = [1, 2, 3, 4]

head = Linkedlist(a[0])
new = head
for i in a[1:]:
    new.next = Linkedlist(i)
    new = new.next 

prev = None 
current = head 

while current :
    next_node = current.next 

    current.next = prev 

    prev = current 
    current = next_node

print_linkedlist(prev)

class Linkedlist():

    def __init__(self, val = 0, next =None):
        self.val = val 
        self.next = next

he = [1, 2, 2, 1,3]

head = Linkedlist(he[0])
new = head

for i in he[1:]:
    new.next = Linkedlist(i)

    new = new.next

print_linkedlist(head)

left = head 
right = head 

while right and right.next :
    
    left = left.next 
    right = right.next.next 

middle = left 
print(middle)

# 1, 2, '2' ,1 

prev = None 
current = middle 

while current:

    next_node = current.next # 1 

    current.next = prev 
    prev = current 
    current = next_node

first = head 
second = prev 

while second :
    if first.val != second.val:
        print('Not Palindrome')
        break
    else:
        first =first.next 
        second = second.next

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

a = [[7,None],[13,0],[11,4],[10,2],[1,0]]

class ll():

    def __init__(self,val=0,next=None,random=None):
        self.val = val 
        self.next = next 
        self.random = random

head = ll(val=a[0][0],random=a[0][1])
new = head 

for i in a[1:]:
    new.next = ll(val=i[0], random=i[1])
    new = new.next

def random_ll(a):
    new = a
    while new :
        print(f'current val and random = {new.val, new.random}')
        new =new.next

d = {}

new = head 
index = 0
while new:
    d.setdefault(index,[]).append(new.val) 
    d.setdefault(index,[]).append(new.random)

    new =new.next
    index = index+1

d = dict(sorted(d.items(), key = lambda x: x[0]))

print(d)

dummy = ll(0)

cur = dummy 

for i,j in d.items():
    cur.next = ll(val=j[0], random=j[1])

    cur = cur.next

random_ll(dummy.next)

dummy.next

random_ll(dummy.next)

# but the problem here is I am just storing the number instead of links

a = [[7,None],[13,0],[11,4],[10,2],[1,0]]

class ll():

    def __init__(self,val=0,next=None,random=None):
        self.val = val 
        self.next = next 
        self.random = random


# intitial linked list creation
head = ll(val=a[0][0],random=a[0][1])
new = head 

for i in a[1:]:
    new.next = ll(val=i[0],random=i[1])

    new=new.next

# deep copy linked list

d = {}
current = head 
while current:
    d[current] = ll(current.val) # we just store the val objects , all the randoms are None
    current = current.next 

print(d)

current = head 

while current:

    new_node = d[current]

    if current.next:
        new_node.next = d[current.next]

    if current.random:
        new_node.random = d[current.random]


    current = current.next

new_head = d[head]

# # 
# Failing because the initla node is created a s numbers not linked lists 
##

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

class dll():
    
    def __init__(self,val,next=None,prev=None):
        self.val= val 
        self.next = next 
        self.prev = prev


def print_ddl(a):
    current = a 
    while current:

        print(f'val, next, prev = {current, current.val, current.next, current.prev}')

        current = current.next 

d = {} 

head = dll(-10)
tail = dll(10)

d[-10] = head 
d[10] = tail
head.next = tail 
tail.prev = head 

print_ddl(head)
print()
print_ddl(tail)

def _insert(e):

    prev = tail.prev # storing head  head <-> tail 
    current = dll(e)
    d[e] = current
    prev.next = current 
    current.prev = prev 

    current.next = tail
    tail.prev = current 

def _remove(e):
    global head,tail
    e = d[e]

    prev = e.prev
    next = e.next 

    if prev == None:
        head = next 
        if next:
            next.prev = None
    elif next==None:
        tail = prev
        if prev:
            prev.next = None

    else:  
        prev.next = next 
        next.prev = prev

_insert(25)

print_ddl(head)

_remove(-10)

print_ddl(head)
