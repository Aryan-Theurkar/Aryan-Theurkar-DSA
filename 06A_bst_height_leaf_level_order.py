# Assignment 6A: BST - Level Order, Height and Leaf Nodes

from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def level_order(root):
    if root is None:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.data, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

def leaf_nodes(root):
    if root:
        if root.left is None and root.right is None:
            print(root.data, end=" ")
        leaf_nodes(root.left)
        leaf_nodes(root.right)

root = None
values = list(map(int, input("Enter BST values: ").split()))
for value in values:
    root = insert(root, value)

print("Original BST level order:")
level_order(root)
print("\nHeight:", height(root))
print("Leaf nodes:")
leaf_nodes(root)
print()
