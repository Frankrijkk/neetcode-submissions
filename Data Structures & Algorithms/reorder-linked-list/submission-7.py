# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # def printlist(h):
        #     if h is None:
        #         print("endList")
        #         return
        #     print(h.val)
        #     printlist(h.next)
        if head.next is None or head.next.next is None:
            return

        slow= head
        fast = head
        while fast is not None and fast.next is not None and fast.next.next is not None:
            slow= slow.next
            fast=fast.next.next
        
        
        mid = slow.next
        slow.next = None
        prev =None
        nxt = mid.next
        while mid is not None:
            mid.next=prev
            prev = mid
            mid = nxt
            if mid is not None:
                nxt = mid.next
        tail = head
        i =0 
        curr1 = head.next
        curr2 = prev
        # printlist(head)
        # printlist(prev)
        while curr1 is not None and curr2 is not None:
            # print(tail.val)
            if i%2==0:
                # print(curr2.val)
                tail.next=curr2
                curr2 = curr2.next
            else:
                # print(curr1.val)
                tail.next=curr1
                curr1 = curr1.next
            tail=tail.next
            i+=1
        if curr1 is None:
            tail.next = curr2
        if curr2 is None:
            tail.next = curr1

      