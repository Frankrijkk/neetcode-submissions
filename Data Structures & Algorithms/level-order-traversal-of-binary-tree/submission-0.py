# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def traverse(self,root,res,count):
        if root==None:
            return
        if len(res) >count:
            res[count].append(root.val)
        else:
            res.append([root.val])
        self.traverse(root.left,res,count+1)
        self.traverse(root.right,res,count+1)
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        self.traverse(root,res,0)
        return res