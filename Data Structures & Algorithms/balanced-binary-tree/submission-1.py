# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        self.ans = True
        def height(root):
            if not root:
                return 0
            if not root.left and not root.right:
                return 1
            lh = height(root.left)
            rh = height(root.right)
            if (lh-rh)>1 or (rh-lh)>1:
                self.ans = False
            
            return max(lh, rh)+1
        height(root)
        return self.ans