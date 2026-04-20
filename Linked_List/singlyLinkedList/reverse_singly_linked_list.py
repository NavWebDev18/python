class Node:
    def __init__(self,val:any)-> None:
        self.val= val 
        self.next = None 

class SlinglyLinkedList:
    def __init__(self)->None:
        self.head = None 

    def append(self,val:any)->None:
        new_node = Node(val)
        if not self.head:
            self.head = new_node 
        else:
            curr = self.head 
            while curr.next is not None:
                curr = curr.next 
            curr.next = new_node 

    def traversal(self):
        if not self.head:
            print("Empty")
        else:
            curr = self.head 
            while curr is not None:
                print(curr.val,end=" ")
                curr = curr.next 
            print()

    def reverseSinglyLinkedList(self):
        curr = self.head 
        stack = []
        while curr is not None:
            stack.append(curr.val)
            curr = curr.next 

        curr = self.head 
        while curr is not None:
            e = stack.pop()
            curr.val = e 
            curr = curr.next 

    def reverseSLLOptimal(self):
        curr_node= self.head 
        prev_node = None 
        while curr_node is not None:
            front_node = curr_node.next
            curr_node.next = prev_node
            prev_node = curr_node
            curr_node = front_node 
    

        self.head = prev_node


sll = SlinglyLinkedList()
values = [1,2,3,4,5,6,7]
for i in values:
    sll.append(i)
sll.traversal()
sll.reverseSLLOptimal()
sll.traversal()
