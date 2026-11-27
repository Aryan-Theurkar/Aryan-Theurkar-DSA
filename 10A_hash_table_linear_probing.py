# Assignment 10A: Hash Table using Linear Probing

size = int(input("Enter hash table size: "))
table = [None] * size

def insert(key):
    index = key % size
    start = index
    while table[index] is not None:
        index = (index + 1) % size
        if index == start:
            print("Hash table is full.")
            return
    table[index] = key
    print("Inserted at index", index)

n = int(input("How many keys do you want to insert? "))
for i in range(n):
    key = int(input("Enter key: "))
    insert(key)

print("Hash table:")
for i in range(size):
    print(i, ":", table[i])
