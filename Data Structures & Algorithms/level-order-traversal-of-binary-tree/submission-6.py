# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
11/29 6:13
'''

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        res = []
        if not root:
            return res
        
        queue.append((root))
        level = 0

        while queue:
            sublist = []
            level+=1
            N = len(queue)
            for i in range(N):
                node = queue.popleft()
                sublist.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(sublist)
        return res


            

        