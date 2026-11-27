# Assignment 5B: Student Admission Record Management using BST

class Node:
    def __init__(self, roll):
        self.roll = roll
        self.left = None
        self.right = None

def insert(root, roll):
    if root is None:
        return Node(roll)
    if roll < root.roll:
        root.left = insert(root.left, roll)
    else:
        root.right = insert(root.right, roll)
    return root

def inorder(root):
    stack = []
    current = root
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        print(current.roll, end=" ")
        current = current.right

def preorder(root):
    if root is None:
        return
    stack = [root]
    while stack:
        node = stack.pop()
        print(node.roll, end=" ")
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

root = None
n = int(input("Enter number of students: "))
for i in range(n):
    roll = int(input("Enter roll number: "))
    root = insert(root, roll)

print("Inorder roll numbers:")
inorder(root)
print("\nPreorder roll numbers:")
preorder(root)
print()
