class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Creating Linked List
ll = LinkedList()

ll.insert_at_beginning(10)
ll.insert_at_beginning(20)
ll.insert_at_beginning(30)

print("Linked List:")
ll.display()
