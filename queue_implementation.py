# Queue Implementation using Python

queue = []

# Enqueue Operation
def enqueue():
    element = int(input("Enter element: "))
    queue.append(element)
    print(element, "inserted successfully")

# Dequeue Operation
def dequeue():
    if len(queue) == 0:
        print("Queue Underflow")
    else:
        print("Deleted element:", queue.pop(0))

# Front Operation
def front():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Front element:", queue[0])

# Display Operation
def display():
    if len(queue) == 0:
        print("Queue is empty")
    else:
        print("Queue elements:", queue)

# Main Menu
while True:
    print("\n--- QUEUE MENU ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Front")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        front()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Program ended")
        break
    else:
        print("Invalid choice")
