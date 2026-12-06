# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        cur1, cur2 = list1, list2
        head, cur = None, None

        if cur1 == None:
            if cur2 == None:
                return
            return cur2
        if cur2 == None and cur1 != None:
            return cur1
            
        if cur1.val < cur2.val:
            head = cur1
            cur = cur1
            cur1 = cur1.next
        else:
            head = cur2
            cur = cur2
            cur2 = cur2.next

        while cur1 and cur2:
            if cur1.val < cur2.val:
                cur.next = cur1
                cur1 = cur1.next
                cur = cur.next
            else:
                cur.next = cur2
                cur2 = cur2.next
                cur = cur.next

        if not cur2:
            cur.next = cur1
        else:
            cur.next = cur2
        
        return head
        