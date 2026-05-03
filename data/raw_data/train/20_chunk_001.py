graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

from collections import deque

start_node = 'A'
seen = set(start_node)
d = deque([start_node])

while d:
    cur = d.popleft()
    neighbors = graph[cur] 

    print(cur, end = ' ')

    for i in neighbors:
        if i not in seen:
            
            seen.add(i)
            d.append(i)

start_node = 'A'
seen = set(start_node)
d = deque([start_node])

outer = []
while d:
    inner = []

    for i in range(len(d)):
        cur = d.popleft()
        inner.append(cur)

        for n in graph[cur]:
            if n not in seen:
                seen.add(n)
                d.append(n)

    outer.append(inner)

print(outer)
