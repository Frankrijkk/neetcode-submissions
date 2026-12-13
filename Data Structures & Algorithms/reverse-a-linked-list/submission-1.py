# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if head is None or head.next is None:
            return head
        curr = head
        nxt = head.next
        curr.next = None
        while nxt.next is not None:
            tmp = nxt.next
            nxt.next = curr

            
            curr = nxt

        
            nxt = tmp
            
        nxt.next = curr


        return nxt
