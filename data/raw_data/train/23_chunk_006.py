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
