# Homework 7
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 1 - Tree Story

from ds_collection import AbstractBinaryTree

class ArrayBinaryTree(AbstractBinaryTree):
    class Position:
        def __init__(self, element, index):
            self._element = element
            self._index = index

        @property
        def element(self):
            if self._index is None:
                raise ValueError("Position is no longer valid")
            return self._element

    def __init__(self):
        self._data = []
        self._size = 0

    def __len__(self):
        return self._size

    def _validate(self, p):
        if not isinstance(p, self.Position):
            raise TypeError("p must be a Position")

        if (p._index is None
                or not 0 <= p._index < len(self._data)
                or self._data[p._index] is not p):
            raise ValueError("Invalid position")

        return p._index

    @property
    def root(self):
        if self.is_empty:
            return None
        return self._data[0]

    def parent(self, p):
        index = self._validate(p)

        if index == 0:
            return None

        return self._data[(index - 1) // 2]

    def left(self, p):
        index = 2 * self._validate(p) + 1

        if index >= len(self._data):
            return None

        return self._data[index]

    def right(self, p):
        index = 2 * self._validate(p) + 2

        if index >= len(self._data):
            return None

        return self._data[index]

    def add_root(self, e):
        if not self.is_empty:
            raise ValueError("Tree is not empty")

        position = self.Position(e, 0)
        self._data = [position]
        self._size = 1
        return position

    def add_left(self, p, e):
        index = 2 * self._validate(p) + 1

        if self.left(p) is not None:
            raise ValueError("Left child already exists")

        while len(self._data) <= index:
            self._data.append(None)

        position = self.Position(e, index)
        self._data[index] = position
        self._size += 1
        return position

    def add_right(self, p, e):
        index = 2 * self._validate(p) + 2

        if self.right(p) is not None:
            raise ValueError("Right child already exists")

        while len(self._data) <= index:
            self._data.append(None)

        position = self.Position(e, index)
        self._data[index] = position
        self._size += 1
        return position

    def set(self, p, e):
        self._validate(p)

        old = p._element
        p._element = e
        return old

    def remove(self, p):
        index = self._validate(p)
        left = self.left(p)
        right = self.right(p)

        if left is not None and right is not None:
            raise ValueError("Position has two children")

        old = p._element
        child = left if left is not None else right
        moves = []

        if child is not None:
            stack = [(child._index, index)]

            while stack:
                old_index, new_index = stack.pop()
                node = self._data[old_index]
                moves.append((node, old_index, new_index))

                left_index = 2 * old_index + 1
                right_index = 2 * old_index + 2

                if left_index < len(self._data):
                    if self._data[left_index] is not None:
                        stack.append((left_index, 2 * new_index + 1))

                if right_index < len(self._data):
                    if self._data[right_index] is not None:
                        stack.append((right_index, 2 * new_index + 2))

        self._data[index] = None

        for node, old_index, new_index in moves:
            self._data[old_index] = None

        for node, old_index, new_index in moves:
            self._data[new_index] = node
            node._index = new_index

        p._index = None
        self._size -= 1

        while self._data and self._data[-1] is None:
            self._data.pop()

        return old

    def attach(self, p, t1, t2):
        index = self._validate(p)

        if type(t1) is not type(self) or type(t2) is not type(self):
            raise TypeError("Tree types must match")

        if t1 is self or t2 is self or t1 is t2:
            raise ValueError("Trees must be separate objects")

        if not self.is_external(p):
            raise ValueError("Position must be a leaf")

        index1 = 2 * index + 1
        index2 = 2 * index + 2

        for tree, target_index in ((t1, index1), (t2, index2)):
            if tree.is_empty:
                continue

            stack = [(0, target_index)]

            while stack:
                old_index, new_index = stack.pop()
                node = tree._data[old_index]

                while len(self._data) <= new_index:
                    self._data.append(None)

                self._data[new_index] = node
                node._index = new_index

                left_index = 2 * old_index + 1
                right_index = 2 * old_index + 2

                if left_index < len(tree._data):
                    if tree._data[left_index] is not None:
                        stack.append((left_index, 2 * new_index + 1))

                if right_index < len(tree._data):
                    if tree._data[right_index] is not None:
                        stack.append((right_index, 2 * new_index + 2))

        self._size += len(t1) + len(t2)

        t1._data = []
        t1._size = 0
        t2._data = []
        t2._size = 0
        
tree = ArrayBinaryTree()
root = tree.add_root(10)
left = tree.add_left(root, 5)
right = tree.add_right(root, 20)

print(list(tree))
print(len(tree))
print(tree.parent(left).element)

tree.set(left, 7)
tree.remove(right)
print(list(tree))

tree.remove(root)
print(tree.root.element)

t1 = ArrayBinaryTree()
t1.add_root(3)
t2 = ArrayBinaryTree()
t2.add_root(9)

tree.attach(tree.root, t1, t2)
print(list(tree))
print(len(t1), len(t2))        

# Time complexity:
# m counts all list slots, including empty ones.
# For operations involving several trees, count their slots together.
# Use the larger count before or after the operation.

# __init__, __len__, _validate, root, parent, left, right,
# set, and Position methods: O(1).
# They access or change a fixed number of values.

# add_root: O(1) — creates one root.

# add_left and add_right: O(m) worst case.
# The list may need to grow to reach the child's index.

# remove: O(m) worst case.
# It may move a subtree and trim empty slots.

# attach: O(m) worst case.
# It moves nodes, grows the list, and empties the donor trees.

# Space: O(m).
# An unbalanced n-node tree can need O(2**n) slots
# because the index layout leaves gaps.