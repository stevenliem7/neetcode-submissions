# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        output = []
        q = deque()
        if root:
            q.append(root)
            output.append([root.val])

        while q:
            temp = []
            for i in range(len(q)):
                node = q.popleft()
                if node.left: 
                    q.append(node.left)
                    temp.append(node.left.val)
                if node.right: 
                    q.append(node.right)
                    temp.append(node.right.val)
            if len(temp) >= 1:
                output.append(temp)
        
        return output