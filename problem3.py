# Homework 7
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 3 - Lost in Expression
from ds_collection import LinkedBinaryTree

class ExpressionTree(LinkedBinaryTree):

    def __init__(self, tokens):
        super().__init__()
        stack = []

        for token in tokens:
            if not isinstance(token, str):
                raise ValueError("Tokens must be strings")

            if token in ("+", "-", "*", "/"):
                if len(stack) < 2:
                    raise ValueError("Invalid postfix expression")

                right = stack.pop()
                left = stack.pop()

                stack.append((token, left, right))

            else:
                float(token)
                stack.append((token, None, None))

        if len(stack) != 1:
            raise ValueError("Invalid postfix expression")

        expression = stack.pop()
        root = self.add_root(expression[0])
        pending = [(root, expression)]

        while pending:
            p, (_, left, right) = pending.pop()

            if left is not None:
                left_position = self.add_left(p, left[0])
                right_position = self.add_right(p, right[0])

                pending.append((right_position, right))
                pending.append((left_position, left))

    def postorder(self):
        if self.is_empty:
            return

        stack = [(self.root, False)]

        while stack:
            p, visited = stack.pop()

            if visited:
                yield p
            else:
                stack.append((p, True))

                right = self.right(p)
                left = self.left(p)

                if right is not None:
                    stack.append((right, False))

                if left is not None:
                    stack.append((left, False))

    def evaluate(self):
        values = []

        for p in self.postorder():
            token = p.element

            if self.is_external(p):
                values.append(float(token))

            else:
                right = values.pop()
                left = values.pop()

                if token == "+":
                    result = left + right
                elif token == "-":
                    result = left - right
                elif token == "*":
                    result = left * right
                else:
                    result = left / right

                values.append(result)

        return values.pop()

    def to_infix(self):
        pieces = []
        stack = [self.root]

        while stack:
            item = stack.pop()

            if isinstance(item, str):
                pieces.append(item)

            elif self.is_external(item):
                pieces.append(item.element)

            else:
                stack.append(")")
                stack.append(self.right(item))
                stack.append(" " + item.element + " ")
                stack.append(self.left(item))
                stack.append("(")

        return "".join(pieces)
    
t = ExpressionTree(
    "3 1 + 3 * 9 5 - 2 + / 3 7 4 - * 6 + -".split()
)

print(len(t))

print(t.to_infix())

print(t.evaluate())

# Assuming constant-length tokens:
# __init__: O(n) — processes each token and creates each node once.
# postorder: O(n) — processes each node a constant number of times.
# evaluate: O(n) — visits each node and calculates each operator once.
# to_infix: O(n) — collects the pieces and joins them once.
# Auxiliary space: O(n) worst case.