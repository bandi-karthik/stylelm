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
