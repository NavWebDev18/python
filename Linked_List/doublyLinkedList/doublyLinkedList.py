class Node:
    def __init__(self,val:any)->None:
        self.val = val 
        self.next = None 
        self.prev = None 

class DoublyLinkedList:
    def __init__(self)-> None:
        self.head = None 
    
    def insert_at_head(self,val:any)->None:
        new_node = Node(val)

        if not self.head:
            self.head = new_node 
        else:
            new_node.next = self.head 
            self.head.prev = new_node 
            self.head = new_node 

    def append(self,val:any)-> None:
        new_node = Node(val)
        if not self.head:
            self.head = new_node 
        else:
            curr = self.head 
            while curr.next:
                curr = curr.next 
            curr.next = new_node 
            new_node.prev = curr 

    def insert_in_between(self,val:any,position:int)->None:
        new_node = Node(val)
        if position == 0:
            self.insert_at_head(val)
            return 
        else:
            curr = self.head 
            count = 0 
            while curr and count < position-1:
                curr = curr.next 
                count += 1

            if curr is None:
                print("Position is out of bound")
                return 

            new_node.next = curr.next 
            new_node.prev = curr 

            if curr.next:
                curr.next.prev = new_node 
            curr.next = new_node



    
    def traversal(self):
        if not self.head:
            print("Doubly Linked List is Empty")
            return
        else:
            curr = self.head 
            while curr.next is not None:
                print(curr.val,end=" ")
                curr = curr.next 
            print() 

        

dll = DoublyLinkedList()
dll.append(8)
dll.traversal()