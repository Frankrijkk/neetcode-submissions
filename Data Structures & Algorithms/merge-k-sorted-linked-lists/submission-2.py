# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 
    def printList(self,l):
        while l:
            print(l.val,end=", ")
            l = l.next
        print()
    def merge(self,l1,l2): # l1.next exists
        head = ListNode()
        res  = head
        while l1 or l2:
        
            if l1 and l2:
                # print(l1.val,l2.val,"mergoin")
                if l1.val>l2.val:
                    res.next = l2
                    l2 = l2.next
                else:
                    res.next = l1
                    l1= l1.next
            elif l1:
                res.next = l1
                l1= l1.next
            else:
                res.next = l2
                l2 = l2.next
            res = res.next
            # self.printList(res)
        return head.next
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) == 2:
            return self.merge(lists[0],lists[1])
        elif len(lists)==1:
            return lists[0]
        m = len(lists)//2
        # print(lists[:m],"----",lists[m:])
        um = self.mergeKLists(lists[:m])
        dois = self.mergeKLists(lists[m:])
        # print(um.val,dois.val)
        return self.merge(um,dois)
        
        
