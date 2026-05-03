graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start_vertex = 'A'
seen = set()
def dfs_graph(start_node):
    if start_node in seen:
        return
    print(start_node,end=" ")
    seen.add(start_node)
    
    for n in graph.get(start_node,[]):
        dfs_graph(n)
    

dfs_graph(start_vertex)

class island:

    def numIslands(self, grid: list[list[str]]):
        if not grid:
            return 0
        
        island_count = 0
        
        rows = len(grid)
        cols = len(grid[0])

        def counts(r,c):
            if r<0 or r>=rows or c<0 or c>=cols or grid[r][c] == '0':
                return 
            
            grid[r][c]='0' # we will come here if the current value is 1 , so making it to 0 so that we dont re count it 


            counts(r+1,c)
            counts(r-1,c) # checking all four directions , if anything that equals to 1, then it is a same land
            counts(r,c+1)
            counts(r,c-1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] =='1':
                    island_count = island_count + 1
                    counts(r,c)

        return island_count

grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]

obj = island()
obj.numIslands(grid)
