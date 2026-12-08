# Stack Implementation using Python

stack = []

# Push Operation
def push():
    element = int(input("Enter element: "))
    stack.append(element)
    print(element, "inserted successfully")

# Pop Operation
def pop():
    if len(stack) == 0:
        print("Stack Underflow")
    else:
        print("Deleted element:", stack.pop())

# Peek Operation
def peek():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Top element:", stack[-1])

# Display Operation
def display():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Stack elements:", stack[::-1])

# Main Menu
while True:
    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        push()
    elif choice == 2:
        pop()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        print("Thank you!")
        break
    else:
        print("Invalid choice")
