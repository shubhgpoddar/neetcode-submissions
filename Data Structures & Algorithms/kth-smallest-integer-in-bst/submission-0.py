# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
11/30 5:43
smallest left, second smallest root, thrid smallest right. same goes for root.
DFS - all the way to the left node, then root then right.
Put all elemts in sorted order and pop until k

'''
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []

        def dfs(root):
            if not root:
                return
            dfs(root.left)
            res.append(root.val)
            dfs(root.right)

            return
        
        dfs(root)

        return res[k-1]


        