# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def printList(self,l):
        i=0
        while l and i<10: 
            print(l.val,end=", ")
            l = l.next
            i+=1
        print()
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        h = ListNode(0,head)
        curr =h
        gnext = curr.next
        prev= None
        while curr.next:
            gnext = curr.next
            c =0
            groupcurr = curr.next
            nxt = groupcurr.next

            i=0
            countcurr = groupcurr
            while i <k:
                
                if not countcurr:
                    return h.next
                # print(countcurr.val,"count")
                countcurr = countcurr.next
                i+=1


            while groupcurr and c<k-1:
                prev = groupcurr
                groupcurr = nxt
                nxt = groupcurr.next
                groupcurr.next = prev
                c+=1
            curr.next = groupcurr
            gnext.next=nxt
            curr = gnext
            n = nxt.val if nxt else None
            # print(prev.val,groupcurr.val,n,curr.val,gnext.val)
            # self.printList(h)
        return h.next