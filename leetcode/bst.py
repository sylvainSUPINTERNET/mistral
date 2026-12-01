class Node:
    __slots__ = ("value", "left", "right", "parent")

    def __init__(self, value, parent=None):
        self.value = value
        self.left = None
        self.right = None
        self.parent = parent


class BST:
    __slots__ = ("root", "_size")

    def __init__(self, values=()):
        self.root = None
        self._size = 0
        for value in values:
            self.insert(value)

    def __len__(self):
        return self._size

    def __contains__(self, value):
        return self.find(value) is not None

    def find(self, value):
        node = self.root
        while node is not None:
            if value < node.value:
                node = node.left
            elif value > node.value:
                node = node.right
            else:
                return node
        return None

    def search(self, value):
        return self.find(value) is not None

    search_optim = search

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
            self._size = 1
            return self.root

        node = self.root
        while True:
            if value < node.value:
                if node.left is None:
                    node.left = Node(value, node)
                    self._size += 1
                    return node.left
                node = node.left
            elif value > node.value:
                if node.right is None:
                    node.right = Node(value, node)
                    self._size += 1
                    return node.right
                node = node.right
            else:
                return node

    def build_insert(self, value):
        self.insert(value)
        return self.root

    def delete(self, value):
        node = self.find(value)
        if node is None:
            return False

        if node.left is not None and node.right is not None:
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node = successor

        child = node.left if node.left is not None else node.right
        if child is not None:
            child.parent = node.parent

        if node.parent is None:
            self.root = child
        elif node is node.parent.left:
            node.parent.left = child
        else:
            node.parent.right = child

        self._size -= 1
        return True

    def inorder(self):
        result = []
        stack = []
        node = self.root
        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append(node.value)
            node = node.right
        return result
