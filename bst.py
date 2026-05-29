class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def get_height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))

    def count_comparisons(self, key):
        count = 0
        curr = self.root

        while curr is not None:
            count += 1
            if key == curr.key:
                break
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right

        return count

    def insert_all(self, keys):
        for key in keys:
            self.insert(key)