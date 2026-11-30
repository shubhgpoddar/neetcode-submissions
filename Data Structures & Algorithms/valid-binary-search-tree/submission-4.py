# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
11/29 6:49
BFS track left and right children values 
'''

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        queue = deque()
        queue.append((root, -float('inf'), float('inf')))

        while queue:
            N = len(queue)

            for i in range(N):
                node, minVal, maxVal = queue.popleft()
                if not (minVal < node.val < maxVal):
                    return False
                if node.left:
                    queue.append((node.left, minVal, node.val))
                        
                if node.right:
                    queue.append((node.right, node.val, maxVal))
                
        return True




        