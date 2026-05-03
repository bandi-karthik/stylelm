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
