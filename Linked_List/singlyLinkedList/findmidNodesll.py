class Node:
    def __init__(self, val: any) -> None:
        self.val = val
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, val: any) -> None:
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
    
    def middleNode(self)->None:
        count = 0 
        curr = self.head 
        while curr is not None:
            count += 1 
            curr = curr.next 
        curr = self.head
        for _ in range(count//2):
            curr = curr.next 
        print(curr.val)

    def midNodeOptimal(self)->None:
        # two pointer approach slow and fast 
        slow = self.head 
        fast = self.head 
        while fast is not None and fast.next is not None:
            slow = slow.next 
            fast = fast.next.next 
        print(slow.val)


sll = SinglyLinkedList()
values = [2,"Naveen",3.14,"True",9,8]
for i in values:
    sll.append(i) 

sll.traversal()
sll.middleNode()
sll.midNodeOptimal()

