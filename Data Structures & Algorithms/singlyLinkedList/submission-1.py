class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        currNode = self.head
        i = 0
        while currNode:
            if i == index:
                return currNode.val
            currNode = currNode.next
            i += 1
        return -1
        

    def insertHead(self, val: int) -> None:
        newNode = ListNode(val)
        if not self.head:
            self.head = newNode
            self.tail = newNode
        else:
            newNode.next = self.head
            self.head = newNode
        return

    def insertTail(self, val: int) -> None:
        newNode = ListNode(val)
        if not self.head:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode
        return
        
    def remove(self, index: int) -> bool:
        if self.get(index) == -1:
            return False

        
        if index == 0:
            self.head = self.head.next
            if not self.head:
                self.tail = None
            return True

        curNode = self.head
        idx = 0
        while curNode:
            if idx == index-1 and curNode.next:
                if curNode.next == self.tail:
                    self.tail = curNode
                curNode.next = curNode.next.next
                return True
            curNode = curNode.next
            idx += 1
        return False
        

    def getValues(self) -> List[int]:
        curNode = self.head
        nodeValues = []
        while curNode:
            nodeValues.append(curNode.val)
            curNode = curNode.next
        return nodeValues
        
