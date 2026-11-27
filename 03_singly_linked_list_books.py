# Assignment 3: Singly Linked List - Book IDs

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = None

def insert_beginning(value):
    global head
    new_node = Node(value)
    new_node.next = head
    head = new_node

def insert_end(value):
    global head
    new_node = Node(value)
    if head is None:
        head = new_node
        return
    temp = head
    while temp.next:
        temp = temp.next
    temp.next = new_node

def delete_beginning():
    global head
    if head is None:
        print("List is empty.")
    else:
        print("Deleted:", head.data)
        head = head.next

def display():
    temp = head
    if temp is None:
        print("List is empty.")
        return
    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")

while True:
    print("\n1. Insert at beginning")
    print("2. Insert at end")
    print("3. Delete from beginning")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        insert_beginning(int(input("Enter book ID: ")))
    elif choice == 2:
        insert_end(int(input("Enter book ID: ")))
    elif choice == 3:
        delete_beginning()
    elif choice == 4:
        display()
    elif choice == 5:
        break
    else:
        print("Invalid choice.")
