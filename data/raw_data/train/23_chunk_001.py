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
