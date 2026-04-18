from typing import Optional

# TreeNode
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Solution
def invertTree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None
    
    # Swap children
    root.left = root.right
    root.right = root.left
    
    # Recurse
    invertTree(root.left)
    invertTree(root.right)
    
    return root

def main():
    print('Hello')

main()