# Assignment 8B: Social Network Connectivity using BFS

n = int(input("Enter number of users: "))
friends = {}

for user in range(n):
    friends[user] = list(map(int, input("Enter friends of user " + str(user) + ": ").split()))

start = int(input("Enter starting user: "))
visited = [False] * n
queue = [start]
visited[start] = True
level = 0

print("Users level by level:")
while queue:
    count = len(queue)
    print("Level", level, ":", end=" ")
    for i in range(count):
        user = queue.pop(0)
        print(user, end=" ")
        for friend in friends[user]:
            if not visited[friend]:
                visited[friend] = True
                queue.append(friend)
    print()
    level += 1
