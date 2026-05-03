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
