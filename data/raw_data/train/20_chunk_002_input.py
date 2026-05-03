def depth_first_traversal(graph, start_node, visited=None):
    if visited is None:
        visited = set()
    if start_node in visited:
        return

    print(start_node, end=' ')
    visited.add(start_node)
    for neighbor in graph.get(start_node, []):
        depth_first_traversal(graph, neighbor, visited)


class IslandCounter:
    def numIslands(self, grid: list[list[str]]):
        if not grid:
            return 0

        row_count = len(grid)
        column_count = len(grid[0])
        island_count = 0

        def sink_land(row, column):
            if row < 0 or row >= row_count or column < 0 or column >= column_count or grid[row][column] == '0':
                return

            grid[row][column] = '0'
            sink_land(row + 1, column)
            sink_land(row - 1, column)
            sink_land(row, column + 1)
            sink_land(row, column - 1)

        for row in range(row_count):
            for column in range(column_count):
                if grid[row][column] == '1':
                    island_count += 1
                    sink_land(row, column)
        return island_count


graph = {'A': ['B', 'C'], 'B': ['A', 'D', 'E'], 'C': ['A', 'F'], 'D': ['B'], 'E': ['B', 'F'], 'F': ['C', 'E']}
depth_first_traversal(graph, 'A')
grid = [['1', '1', '1', '1', '0'], ['1', '1', '0', '1', '0'], ['1', '1', '0', '0', '0'], ['0', '0', '0', '0', '0']]
print(IslandCounter().numIslands(grid))
