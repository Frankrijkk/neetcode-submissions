"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None :
            return None
        nhead = Node(head.val)
        ncurr = nhead
        if head.next is None:
            if head.random is None:
                nhead.random = None
            else:
                nhead.random = nhead
            return nhead
        curr = head.next
        oldToNew = {head:nhead,None:None}
        while curr is not None:
            ncurr.next = Node(curr.val)
            oldToNew[curr] = ncurr.next
            curr = curr.next
            ncurr= ncurr.next
        ncurr = nhead
        curr = head
        # for p in oldToNew:
        #     if p is not None:
        #         print(p.val,oldToNew[p].val) 
        while ncurr is not None:
            # print(ncurr.val,curr.val)
            ncurr.random = oldToNew[curr.random]
            # tp = curr.random.val if curr.random is not None else None
            # tp2 = oldToNew[curr.random].val if curr.random is not None else None
            # print(tp,tp2)
            # print("---")
            ncurr = ncurr.next
            curr = curr.next
            
        return nhead



