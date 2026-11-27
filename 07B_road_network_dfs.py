# Assignment 7B: Road Network Exploration using DFS

n = int(input("Enter number of locations: "))
graph = []

print("Enter adjacency matrix (1 means road, 0 means no road):")
for i in range(n):
    graph.append(list(map(int, input().split())))

start = int(input("Enter starting location number (0 to n-1): "))
visited = [False] * n

def dfs(location):
    visited[location] = True
    print("Location", location)
    for next_location in range(n):
        if graph[location][next_location] == 1 and not visited[next_location]:
            dfs(next_location)

print("Connected locations explored by DFS:")
dfs(start)
