# Assignment 11B: Online Leaderboard Ranking using Heap Sort

def heapify_max(scores, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and scores[left] > scores[largest]:
        largest = left
    if right < n and scores[right] > scores[largest]:
        largest = right

    if largest != i:
        scores[i], scores[largest] = scores[largest], scores[i]
        heapify_max(scores, n, largest)

def heap_sort(scores):
    n = len(scores)

    for i in range(n // 2 - 1, -1, -1):
        heapify_max(scores, n, i)

    for i in range(n - 1, 0, -1):
        scores[0], scores[i] = scores[i], scores[0]
        heapify_max(scores, i, 0)

scores = list(map(int, input("Enter player scores: ").split()))
heap_sort(scores)
print("Leaderboard (ascending scores):", scores)
print("Leaderboard (descending scores):", scores[::-1])
