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
