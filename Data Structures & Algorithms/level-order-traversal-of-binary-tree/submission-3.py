# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from queue import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        if not root:
            return []
        q.append((root,0))
        res = []
        while q:
            el, i = q.popleft()
            if el.left:
                q.append((el.left,i+1))
            if el.right:
                q.append((el.right,i+1))
            if i<len(res):
                res[i].append(el.val)
            else:
                res.append([el.val])
        return res