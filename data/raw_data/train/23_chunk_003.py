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
