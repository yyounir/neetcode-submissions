class ListNode:
    def __init__(self, value, next = None):
        self.value = value
        self.next = next

class LinkedList:
    
    def __init__(self):
        # Temp node
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        count = 0
        current = self.head.next

        while(current):
            if(count == index):
                return current.value
            else:
                count += 1
                current = current.next
        
        return -1 # Index out of bounds


    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node

        if(not new_node.next):
            # List empty before inserting
            self.tail = new_node


    def insertTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next
        pass        

    def remove(self, index: int) -> bool:
        i = 0
        current = self.head

        while(current and i < index):
            # Move curr to node before target node            
            i += 1
            current = current.next

        if(current and current.next):
            if(current.next == self.tail):
                # If we need to remove the last node
                self.tail = current
            # Make it point to the node after the next node
            current.next = current.next.next
            return True
        return False
        pass

    def getValues(self) -> List[int]:
        current = self.head.next
        lst = []

        while(current):
            lst.append(current.value)
            current = current.next

        return lst
        pass