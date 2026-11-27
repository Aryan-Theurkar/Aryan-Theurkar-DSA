# Assignment 1: Stack - Returned Books

stack = []

while True:
    print("\n1. Return Book (Push)")
    print("2. Arrange Book (Pop)")
    print("3. Top Book (Peek)")
    print("4. Display Stack")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        book = input("Enter book name: ")
        stack.append(book)
        print("Book added.")
    elif choice == 2:
        if len(stack) == 0:
            print("Stack is empty.")
        else:
            print("Arranged book:", stack.pop())
    elif choice == 3:
        if len(stack) == 0:
            print("Stack is empty.")
        else:
            print("Top book:", stack[-1])
    elif choice == 4:
        if len(stack) == 0:
            print("Stack is empty.")
        else:
            print("Stack:", stack[::-1])
    elif choice == 5:
        break
    else:
        print("Invalid choice.")
