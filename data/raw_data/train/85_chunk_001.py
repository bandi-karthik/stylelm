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

r = [3, 9, 20, None, None, 15, 7]

initial_node = Tree(r[0])

from collections import deque

d = deque([initial_node])

i = 1
while i<len(r):

    current = d.popleft()

    if r[i] is not None:
        created_node = Tree(r[i])
        current.left = created_node

        d.append(created_node)

    i = i+1 

    if i<len(r) and r[i] is not None:
        created_node = Tree(r[i])
        current.right = created_node

        d.append(created_node)
    
    i = i+1

def count_depth(node):

    if not node:
        return 0 # for number of nodes (we calculate the height as count of nodes along the longest path to the leaf)
        # return -1 this for number of edges

    left_dep = count_depth(node.left)
    right_dep = count_depth(node.right)

    return 1+ max(left_dep,right_dep) # to get the complete count of nodes we just add a + left_depth + right_depth 

print(count_depth(initial_node))

class dia:
    def diameter(self,node,max_dia=0):
        self.max_dia = max_dia
        self.node = node
        def height(node):

            if not node:
                return -1 
            
            left_dia = height(node.left)
            right_dia = height(node.right)

            current_dia = (1+left_dia) + (1+right_dia)

            self.max_dia = max(self.max_dia,current_dia)

            return 1 + max(left_dia,right_dia)

        height(self.node)
        print(self.max_dia)

obj = dia()
obj.diameter(initial_node)

class indentical:

    def similar(self,node):
        self.node = node
        self.compare = []
        def pre_order(node):

            if not node:
                self.compare.append(None)
                return 
            
            self.compare.append(node.val)

            pre_order(node.left)
            pre_order(node.right)

        pre_order(node)

        return self.compare

        
obj = indentical()
first = obj.similar(initial_node)
second = obj.similar(initial_node)

if first == second:
    print('identical')
else:
    print('not identical')

def identical(node1,node2):

    if not node1 and not node2: # if both the trees reached end  that is left , right are None, then it is identical 
        return True 
    
    if not node1 or not node2 or (node1.val != node2.val): # if the values are not same or any of the tree has reach end that is None
        return False
    
    return (identical(node1.left,node2.left) and identical(node1.right,node2.right))

identical(initial_node,initial_node)

# in the original tree , we go by each node and from there to the rest of tree it becomes as new tree, we see if this part is equal to the required sub tree using identical tree logic
# if same them subtree exists.

class subtree_check:

    def identical(self,node1,node2):

        if not node1 and not node2:
            return True 
        
        if not node1 or not node2 or node1.val != node2.val :
            return False 
        
        return (identical(node1.left,node2.left) and identical(node1.right, node2.right))
    
    def sub(self,tree,subtree):

        if not tree:
            return False 
        
        if not subtree:
            return True

        if self.identical(tree,subtree):
            return True 
        
        return (self.sub(tree.left,subtree) or (self.sub(tree.right,subtree))) # using or because we need to check the subtree ocurance is both the left side and right side of the root.

def balanced_bin_tree(node):

    if not node :
        return -1

    left_depth = balanced_bin_tree(node.left)
    if left_depth is None:
        return None 
    right_depth = balanced_bin_tree(node.right)
    if right_depth is None:
        return None

    current = abs((left_depth) - (right_depth))
    if current>1:
        return None 

    return 1+max(left_depth,right_depth)
    
print(bool(balanced_bin_tree(initial_node)))

class Tree:
    def __init__(self,val,left=None,right=None):
        self.val=val 
        self.left = left 
        self.right = right

a = [3, 9, 20, None, None, 15, 7]

initial = Tree(a[0])

d = deque([initial])

i = 1 
while i < len(a):

    cur = d.popleft()
    
    if a[i] is not None:
        created_node = Tree(a[i])
        cur.left = created_node

        d.append(created_node)

    i = i+1 

    if i< len(a) and a[i] is not None:
        created_node = Tree(a[i])
        cur.right = created_node

        d.append(created_node)

    i = i+1 



final =[]
print_tree(initial)
print(final)

d= deque([initial])

outer = []

while d:
    d_len = len(d)
    inner = []

    for i in range(d_len):
        cur = d.popleft()

        inner.append(cur.val)

        if cur.left:
            d.append(cur.left)
        
        if cur.right:
            d.append(cur.right)
    
    outer.append(inner)

print(outer)

def valid_bst(node,min_value,max_value):

    if not node:
        return True 

    if not (min_value < node.val < max_value):
        return False 


    return (valid_bst(node.left,min_value,node.val) and (valid_bst(node.right,node.val,max_value)))
    

valid_bst(initial,float('-inf'),float('inf'))

final = 0
def tree_sum(node):
    global final

    if not node:
        return 
    
    final = final + node.val 

    tree_sum(node.left)
    tree_sum(node.right)
    
tree_sum(initial)
print(final)

final = []
k=1

def small(node):
    global final

    if not node:
        return 
    
    
    
    small(node.left)

    if len(final) ==k:
        return 
    
    final.append(node.val)

    small(node.right)

small(bst_node)
print(final[k-1])

class Solution:

    def __init__(self):
        self.val= 0

    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root,max_val):

            if not root:
                return 

            if root.val>=max_val:
                self.val = self.val + 1  

            new_max = max(root.val,max_val)

            dfs(root.left,new_max )
            dfs(root.right,new_max)

        dfs(root,root.val)

        return self.val

d = deque([root_node])

outer = []

while d:

    inner = []

    d_len = len(d)

    

    for i in range(d_len):

        cur = d.popleft()

        inner.append(cur.val)

        if cur.left:
            d.append(cur.left)

        if cur.right:
            d.append(cur.right)


    outer.append(inner[-1])

print(outer)

final = []
print_tree(root_node)
print(final)

class TreeNode:
    def __init__(self,val,left=None,right=None):
        self.val= val 
        self.left = left 
        self.right = right

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':

        if not root : return
 

        if p.val<root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left,p,q)
        
        if p.val>root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right,p,q)

        else:
            return root.val

def lca_bin_tree(node,p,q):

    if not node or node == p or node ==q:
        return node
    
    left = lca_bin_tree(node.left,p,q)
    right = lca_bin_tree(node.right,p,q)

    if left and right:
        return node 


    return left or right

preorder = [3, 9, 20, 15, 7]
inorder = [9, 3, 15, 20, 7]


def create_tree(preorder,inorder):
    if not preorder or not inorder:
        return None

    initial = TreeNode(preorder[0])

    index = inorder.index(preorder[0])

    initial.left = create_tree(preorder[1:index+1], inorder[:index])
    initial.right = create_tree(preorder[index + 1:],inorder[index+1:])

    return initial

root_node = create_tree(preorder,inorder)

final = []
print_tree(root_node)
print(final)

class sumpath:

    def __init__(self):
        self.max_sum = float('-inf')

    def maxpath(self,node):
        if not node:
            return 0 
        
        left = max(self.maxpath(node.left),0)
        right = max(self.maxpath(node.right),0)

        self.max_sum = max(self.max_sum , left+right+node.val)

        return node.val + max(left,right)
    
obj = sumpath()

obj.maxpath(root_node)
print(obj.max_sum)
