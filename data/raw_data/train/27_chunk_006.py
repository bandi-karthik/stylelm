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
