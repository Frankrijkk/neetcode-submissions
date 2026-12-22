# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from queue import Queue
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = Queue()
        if not root:
            return []
        q.put((root,0))
        res = []
        while 0<q.qsize():
            el, i = q.get()
            if el.left:
                q.put((el.left,i+1))
            if el.right:
                q.put((el.right,i+1))
            if i<len(res):
                res[i].append(el.val)
            else:
                res.append([el.val])
        return res