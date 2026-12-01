# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
11/30 5:43 5:50
smallest left, second smallest root, thrid smallest right. same goes for root.
DFS - all the way to the left node, then root then right. => inorder traversal
Put all elemts in sorted order and pop until k

'''
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = root.val

        def dfs(root):
            nonlocal k, res
            if not root:
                return
            dfs(root.left)
            # if k==0:
            #     return
            k-=1
            if k==0:
                res = root.val
                return
            dfs(root.right)
            return
        
        dfs(root)

        return res


        