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
