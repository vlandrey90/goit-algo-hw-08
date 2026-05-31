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

    def sum_values(self):
        return self._sum_values(self.root)

    def _sum_values(self, node):
        if node is None:
            return 0

        return node.key + self._sum_values(node.left) + self._sum_values(node.right)


if __name__ == "__main__":
    tree = BinarySearchTree()

    values = [20, 10, 30, 5, 15, 25, 35, 3]
    for value in values:
        tree.insert(value)

    total_sum = tree.sum_values()

    print(f"Сума всіх значень у дереві: {total_sum}")