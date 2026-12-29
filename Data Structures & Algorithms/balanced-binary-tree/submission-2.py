# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        # self.ans = True
        # def height(root):
        #     if not root:
        #         return 0
        #     lh = height(root.left)
        #     rh = height(root.right)
        #     if abs(rh-lh)>1:
        #         self.ans = False
            
        #     return max(lh, rh)+1
        # height(root)
        # return self.ans

        # APPROACH 2
        def height(root):
            if not root:
                return 0
            lh = height(root.left)
            if lh==-1:
                return -1
            rh = height(root.right)
            if rh==-1:
                return -1
            if abs(lh-rh)>1:
                return -1
            return max(lh, rh)+1
        
        return height(root)!=-1