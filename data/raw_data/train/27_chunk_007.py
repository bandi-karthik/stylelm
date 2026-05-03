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
