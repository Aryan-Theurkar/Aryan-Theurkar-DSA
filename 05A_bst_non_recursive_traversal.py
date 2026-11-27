# Assignment 5A: BST - Non-recursive Inorder and Preorder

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

def inorder(root):
    stack = []
    current = root
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        print(current.data, end=" ")
        current = current.right

def preorder(root):
    if root is None:
        return
    stack = [root]
    while stack:
        node = stack.pop()
        print(node.data, end=" ")
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

root = None
values = list(map(int, input("Enter numbers separated by spaces: ").split()))
for value in values:
    root = insert(root, value)

print("Inorder:")
inorder(root)
print("\nPreorder:")
preorder(root)
print()
