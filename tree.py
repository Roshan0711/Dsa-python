#BST

class tree:
    def __init__(self,data):
        self.right = None
        self.left = None
        self.data = data


def insert(root,key):
    if root is none:
        return tree(root)
    else:
        if root.data < key:
            root.right = insert(root.right,key)
        else:
            root.left = insert(root.right,key)
    return root