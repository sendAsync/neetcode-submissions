# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        st =[]
        result = []
        while True:
            while root:
                st.append(root)
                root =root.left
            
            if not st:
                return result
            
            cur= st.pop()
            result.append(cur.val)
            root = cur.right

        return result
