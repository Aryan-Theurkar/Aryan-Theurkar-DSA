# Assignment 10B: Parking Slot Allocation using Linear Probing

size = int(input("Enter number of parking slots: "))
slots = [None] * size

def park_vehicle(vehicle_number):
    index = vehicle_number % size
    start = index
    while slots[index] is not None:
        index = (index + 1) % size
        if index == start:
            print("No parking slot available.")
            return
    slots[index] = vehicle_number
    print("Vehicle parked in slot", index)

n = int(input("Enter number of vehicles: "))
for i in range(n):
    number = int(input("Enter vehicle number (numeric): "))
    park_vehicle(number)

print("Parking slots:")
for i in range(size):
    print("Slot", i, ":", slots[i])
