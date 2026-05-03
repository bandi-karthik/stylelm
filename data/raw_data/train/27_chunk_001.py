class Tree:

    def __init__(self,val=0,left=None,right=None):
        self.val= val 
        self.left = left
        self.right = right

l = [3, 9, 20, None, None, 15, 7]

from collections import deque

root_node = Tree(val = l[0])

d = deque([root_node])


i = 1 
while i<len(l) and d:

    current = d.popleft()
    
    if l[i] is not None :
        left_node = Tree(l[i])
        current.left = left_node

        d.append(left_node)
    i= i+1 

    if i<len(l) and l[i] is not None:
        right_node = Tree(l[i])
        current.right = right_node
        d.append(right_node)

    i = i+1

final = []
def print_tree(node):
    global final

    if not node:
        return

    final.append(node.val)
    print_tree(node.left)
    print_tree(node.right)

class Tree:
    def __init__(self,val=0,left=None,right = None):
        self.val=val 
        self.left = left 
        self.right = right 

a = [3, 1, 4, 2]

bst_node = Tree(a[0])

for i in a[1:]:

    val = i
    current = bst_node

    while True:
        if val<current.val:
            if current.left is None:
                current.left = Tree(val)
                break
            current = current.left 
        else:
            if current.right is None:
                current.right = Tree(val)
                break
            current = current.right

final = []
print_tree(bst_node)
print(final)

def pre_traversal(node):

    if not node:
        return 
    
    node.left , node.right = node.right, node.left 
    
    pre_traversal(node.left)
    pre_traversal(node.right)


# can be done simialrly wth post traversal as well 

# for in traversal
