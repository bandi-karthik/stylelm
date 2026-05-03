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
