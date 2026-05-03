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
