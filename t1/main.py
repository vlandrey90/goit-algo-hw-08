class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)

        return node

    def find_min(self):
        if self.root is None:
            return None

        current = self.root

        while current.left is not None:
            current = current.left

        return current.key


if __name__ == "__main__":
    tree = BinarySearchTree()

    values = [20, 10, 30, 5, 15, 25, 35, 3]
    for value in values:
        tree.insert(value)

    min_value = tree.find_min()

    print(f"Найменше значення в дереві: {min_value}")