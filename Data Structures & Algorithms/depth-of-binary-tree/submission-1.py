# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def helper(root, depth):
            if root is None:
                return 1
            
            depth_left = depth_right = 0
        
            if root.left: 
                depth_left = helper(root.left, depth)
            if root.right: 
                depth_right = helper(root.right, depth)
            
            depth = max(depth_left, depth_right)

            depth += 1

            return depth
        
        if not root:
            return 0
        return helper(root, 1)
        