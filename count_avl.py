from avl import AVLTree


class AVLTreeWithCount(AVLTree):
    """AVL Tree Child Class yang mewarisi sifat AVLTree"""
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

    def get_total_height(self):
        """Helper method untuk mengakses height dari root"""
        return self.get_height(self.root)