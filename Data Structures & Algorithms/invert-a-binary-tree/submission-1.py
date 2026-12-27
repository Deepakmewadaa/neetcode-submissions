# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # if not root:
        #     return None
        # if not root.left and not root.right:
        #     return root
        
        # left_ans = self.invertTree(root.left)
        # right_ans = self.invertTree(root.right)

        # root.left = right_ans
        # root.right = left_ans
        # return root

        if not root :
            return 
        self.invertTree(root.left)
        self.invertTree(root.right)
        root.left, root.right = root.right, root.left
        return root