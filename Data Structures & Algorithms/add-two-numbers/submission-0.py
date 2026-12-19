# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    
        head= ListNode((l1.val+l2.val)%10)
        leftover = (l1.val+l2.val)//10
        curr = head
        l1 = l1.next 
        l2 = l2.next
        while l1 and l2:
            sm = l1.val + l2.val+ leftover
            curr.next = ListNode(sm%10)
            leftover = sm//10
            curr = curr.next
            l1=l1.next
            l2= l2.next
        
        while l2:
            curr.next = ListNode((l2.val+leftover)%10)
            leftover = (l2.val +leftover)//10
            curr = curr.next
            l2 = l2.next
        while l1:
            curr.next = ListNode((l1.val+leftover)%10)
            leftover = (l1.val +leftover)//10 
            curr= curr.next
            l1 = l1.next
        if leftover:
            curr.next = ListNode(leftover)
        

        return head
        