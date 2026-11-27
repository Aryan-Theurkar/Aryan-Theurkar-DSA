# Assignment 8A: BFS using Adjacency List

n = int(input("Enter number of vertices: "))
graph = {}

for i in range(n):
    graph[i] = list(map(int, input("Enter neighbours of vertex " + str(i) + ": ").split()))

start = int(input("Enter starting vertex: "))
visited = [False] * n
queue = [start]
visited[start] = True

print("BFS traversal:")
while queue:
    vertex = queue.pop(0)
    print(vertex, end=" ")
    for neighbour in graph[vertex]:
        if not visited[neighbour]:
            visited[neighbour] = True
            queue.append(neighbour)
print()
