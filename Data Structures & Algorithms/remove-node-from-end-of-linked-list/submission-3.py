# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def countFromEnd(node):
            if node is None:
                return 0
            count = countFromEnd(node.next)
            if count ==n:
                node.next = node.next.next
                

            return 1 + count
        if countFromEnd(head) == n:
            return head.next
        return head

        