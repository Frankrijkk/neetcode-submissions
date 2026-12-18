# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        it = head
        i=0
        while it.next is not None and it.next.next is not None:
            it2 = it
            print(it.next.val)
            while it2.next is not None and it2.next.next is not None:
                it2= it2.next
                
            tmp1= it2.next
            it2.next = None
            it2 = tmp1

            tmp = it.next
            it.next = it2
            it2.next = tmp
            # print(it.val,it.next.val,it.next.next.val)
            # print(it.val,tmp.val,it2.val,tmp.next.val)
            it = tmp
            
        
        

         
     
       
        

        