# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.arr = []
        self.cnt = 0
        self.inorder(root, k)

        print(self.arr)
        return self.arr[-1]

    def inorder(self, root, k):
        if not root or self.cnt == k:
            return

        self.inorder(root.left, k)

        if self.cnt == k:
            return
            
        self.arr.append(root.val)
        self.cnt += 1
        self.inorder(root.right, k)
