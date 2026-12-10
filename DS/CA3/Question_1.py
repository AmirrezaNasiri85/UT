import sys


class Node:
    def __init__(self, value):
        self.value = value
        self.count = 1
        self.size = 1
        self.height = 1
        self.left_child = None
        self.right_child = None


def get_height(node):
    return node.height if node else 0


def get_size(node):
    return node.size if node else 0


def update(node):
    if node:
        node.height = 1 + max(
            get_height(node.left_child),
            get_height(node.right_child)
        )

        node.size = (
            node.count
            + get_size(node.left_child)
            + get_size(node.right_child)
        )


def balance_factor(node):
    return get_height(node.left_child) - get_height(node.right_child)


def rotate_right(y):
    x = y.left_child
    temp = x.right_child

    x.right_child = y
    y.left_child = temp

    update(y)
    update(x)

    return x


def rotate_left(x):
    y = x.right_child
    temp = y.left_child

    y.left_child = x
    x.right_child = temp

    update(x)
    update(y)

    return y


def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left_child = insert(root.left_child, value)

    elif value > root.value:
        root.right_child = insert(root.right_child, value)

    else:
        root.count += 1
        update(root)
        return root

    update(root)

    bf = balance_factor(root)

    if bf > 1:
        if value > root.left_child.value:
            root.left_child = rotate_left(root.left_child)

        return rotate_right(root)

    if bf < -1:
        if value < root.right_child.value:
            root.right_child = rotate_right(root.right_child)

        return rotate_left(root)

    return root

def rank(root, value):
    if root is None:
        return 0

    if value < root.value:
        return rank(root.left_child, value)

    return (
        get_size(root.left_child)
        + root.count
        + rank(root.right_child, value)
    )


def combinations_3(k):
    if k < 3:
        return 0

    return k * (k - 1) * (k - 2) // 6


def traverse(root):
    if root is None:
        return 0

    yield from traverse(root.left_child)
    yield root
    yield from traverse(root.right_child)


def main():
    n, d = map(int, sys.stdin.buffer.readline().split())

    root = None

    for value in map(int, sys.stdin.buffer.readline().split()):
        root = insert(root, value)

    answer = 0

    for node in traverse(root):
        x = node.value
        f = node.count

        total = rank(root, x + d) - rank(root, x - 1)

        answer += (
            combinations_3(total)
            - combinations_3(total - f)
        )

    print(answer)


if __name__ == "__main__":
    main()
