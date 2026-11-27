# Assignment 4B: Library Catalog Navigation using a Binary Tree

class Node:
    def __init__(self, book_id):
        self.book_id = book_id
        self.left = None
        self.right = None

def inorder(root):
    if root:
        inorder(root.left)
        print(root.book_id, end=" ")
        inorder(root.right)

def preorder(root):
    if root:
        print(root.book_id, end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.book_id, end=" ")

# Sample library catalog tree
root = Node("B100")
root.left = Node("B050")
root.right = Node("B150")
root.left.left = Node("B025")
root.left.right = Node("B075")

print("Inorder navigation:")
inorder(root)
print("\nPreorder navigation:")
preorder(root)
print("\nPostorder navigation:")
postorder(root)
print()
