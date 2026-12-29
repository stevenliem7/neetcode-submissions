# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.count = 0
        self.found = float("inf")

        def helper(root, k):
            if not root:
                return 0
            
            # perform in-order traversal: left -> curr -> right
            helper(root.left, k)

            self.count += 1
            if self.count == k:
                self.found = root.val

            helper(root.right, k)
            
        helper(root,k)
        return self.found
 