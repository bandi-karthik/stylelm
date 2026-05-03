inp = [[2,4],[1,3],[2,4],[1,3]]

d= {}

for i in range(1,len(inp)-1):
    cur = inp[i]
    d[cur[-1]] = inp[i+1]
    d[cur[0]] = inp[i-1]

visited = set()
def clone(start):
    if start in visited:
        return 
    print(start,end=' ')
    visited.add(start) 

    for n in d.get(start,[]):
        clone(n)

clone(inp[0][0])

class node:
    def __init__(self,val=0, neigh=None):
        self.val = val 
        self.neigh = neigh if neigh else []

class clone:
    def clone_graph(self,inp_node):
        self.clone_map = {}

        def df_clone(inp):
            if inp in self.clone_map:
                return self.clone_map[inp]
            
            new_node = node(inp) 

            self.clone_map[inp] = new_node 

            for n in inp_node.neigh:
                new_node.neigh.append(df_clone(n))

            return new_node

        if not inp_node:
            return None 
        
        return df_clone(inp_node)
