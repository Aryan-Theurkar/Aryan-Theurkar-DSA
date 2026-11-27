# Assignment 2: Queue using an Array - Ticket Counter

queue = []
size = int(input("Enter queue size: "))

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        if len(queue) == size:
            print("Queue is full.")
        else:
            customer = input("Enter customer name: ")
            queue.append(customer)
            print("Customer added.")
    elif choice == 2:
        if len(queue) == 0:
            print("Queue is empty.")
        else:
            print("Served customer:", queue.pop(0))
    elif choice == 3:
        print("Queue:", queue)
    elif choice == 4:
        break
    else:
        print("Invalid choice.")
