# Assignment 6B: Employee Database Analysis using BST

from collections import deque

class Node:
    def __init__(self, emp_id):
        self.emp_id = emp_id
        self.left = None
        self.right = None

def insert(root, emp_id):
    if root is None:
        return Node(emp_id)
    if emp_id < root.emp_id:
        root.left = insert(root.left, emp_id)
    else:
        root.right = insert(root.right, emp_id)
    return root

def level_order(root):
    if root is None:
        return
    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.emp_id, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))

def show_leaf_employees(root):
    if root:
        if root.left is None and root.right is None:
            print(root.emp_id, end=" ")
        show_leaf_employees(root.left)
        show_leaf_employees(root.right)

root = None
ids = list(map(int, input("Enter employee IDs: ").split()))
for emp_id in ids:
    root = insert(root, emp_id)

print("BST level order:")
level_order(root)
print("\nHeight:", height(root))
print("Leaf employee IDs:")
show_leaf_employees(root)
print()
