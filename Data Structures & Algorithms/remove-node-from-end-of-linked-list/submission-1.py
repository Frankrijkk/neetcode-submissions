# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        h = head
        prevl = None
        l = head
        r = head
        i = 1
        if r.next is None:
            return
        while r.next is not None and i<n:
            r = r.next
            i+=1
        
        while r.next is not None:
            r=r.next
            prevl = l
            l = l.next

        if prevl is not None:
            prevl.next = l.next
        else:
            return l.next
        return h