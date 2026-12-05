class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:

        if not root:
            return None

        # Search for the node
        if key < root.val:
            root.left = self.deleteNode(root.left, key)

        elif key > root.val:
            root.right = self.deleteNode(root.right, key)

        else:
            # Case 1 and 2: No children or only right child
            if not root.left:
                return root.right

            # Case 3: Only left child
            if not root.right:
                return root.left

            # Case 4: Two children
            curr = root.right

            # Find leftmost node in right subtree
            while curr.left:
                curr = curr.left

            # Attach original left subtree
            curr.left = root.left

            return root.right

        return root