# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''
11/29 5:48
'''

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        queue = deque()
        if not root and not subRoot:
            return True
        if (not root and subRoot) or (root and not subRoot):
            return False
        queue.append((root))

        while queue:
            node = queue.popleft()
            if node.val == subRoot.val:
                if self.isSameTree(node, subRoot):
                    return True
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return False
    
    def isSameTree(self, root, subRoot):
        if not root and subRoot:
            return False
        if root and not subRoot:
            return False
        if not root and not subRoot:
            return True
        if root.val!=subRoot.val:
            return False
        isLeftSame = self.isSameTree(root.left, subRoot.left)
        isRightSame = self.isSameTree(root.right, subRoot.right)
        return isLeftSame and isRightSame
            
        
        