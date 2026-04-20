class Node:
    def __init__(self, data: any) -> None:
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head = None

    def append(self, data: any) -> None:
        new_node = Node(data)

        if not self.head:
            self.head = new_node

        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next

            curr.next = new_node

    def traversal(self) -> None:

        if not self.head:
            print("singly linked list is empty")
        else:
            curr = self.head
            while curr is not None:
                print(curr.data, end=" ")
                curr = curr.next
            print()

    def insertNode(self, data: any, position: int) -> None:
        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            count = 0
            prev_node = None
            curr_node = self.head

            while curr_node is not None and count < position:
                prev_node = curr_node
                curr_node = curr_node.next
                count += 1

            prev_node.next = new_node
            new_node.next = curr_node

    def deleteNode(self, data: any) -> None:
        temp = self.head
        if temp.next is not None:
            if temp.data == data:
                self.head = temp.next
                temp.next = None
                del temp
            else:
                prev_node = None
                isFound = False
                while temp is not None:
                    if temp.data == data:
                        isFound = True 
                        break 
                    prev_node = temp 
                    temp = temp.next  

                if isFound:
                    prev_node.next = temp.next
                    del temp 
                else:
                    print("Node is not found")


sll = SinglyLinkedList()
sll.append("Naveen")
sll.append(1)
sll.append(7)
sll.append(18)
sll.insertNode("Poluboyina", 0)
sll.insertNode("yadav", 5)
sll.deleteNode(18)
sll.deleteNode("Yadav")
sll.traversal()
