# Assignment 7A: DFS using Adjacency Matrix

n = int(input("Enter number of vertices: "))
graph = []

print("Enter adjacency matrix:")
for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

start = int(input("Enter starting vertex (0 to n-1): "))
visited = [False] * n

def dfs(vertex):
    print(vertex, end=" ")
    visited[vertex] = True
    for i in range(n):
        if graph[vertex][i] == 1 and not visited[i]:
            dfs(i)

print("DFS traversal:")
dfs(start)
print()
