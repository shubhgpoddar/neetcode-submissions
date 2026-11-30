# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
6:43 11/29 bfs approach
'''

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        if not root:
            return count

        queue = deque()
        queue.append((root, root.val))

        while queue:
            N = len(queue)
            for i in range(N):
                node, maxVal = queue.popleft()

                if node.val >= maxVal:
                    count+=1
                maxVal = max(maxVal, node.val)
                if node.left:
                    queue.append((node.left, maxVal))
                if node.right:
                    queue.append((node.right, maxVal))
        return count


        