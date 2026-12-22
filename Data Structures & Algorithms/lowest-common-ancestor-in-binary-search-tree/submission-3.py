# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestFrom(self,root):
        if not root.left:
            return root
        else:
            return self.lowestFrom(root.left) 

    def highestFrom(self,root):
        if not root.right:
            return root
        else:
            return self.highestFrom(root.right) 

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val>q.val:
            p,q = q,p 
        lowestancestor=root
    
        if (root == p  or root == q):
            return root
        
        if not root.left:
            return self.lowestCommonAncestor(root.right,p,q)

        if not root.right:
            return self.lowestCommonAncestor(root.left,p,q)
        r = self.lowestFrom(root.right)
        l = self.highestFrom(root.left)
        if r.val> q.val:
            return self.lowestCommonAncestor(root.left,p,q)
        elif l.val<p.val:
            return self.lowestCommonAncestor(root.right,p,q)
        else:
            return root

#    #    5
#    3        8
# 1    4   7     9
#   2      