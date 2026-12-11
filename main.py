from collections import deque, defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Завдання 1 
def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# Завдання 2 
def is_symmetric(root: TreeNode) -> bool:
    def is_mirror(t1: TreeNode, t2: TreeNode) -> bool:
        if not t1 and not t2:
            return True
        if not t1 or not t2 or t1.val != t2.val:
            return False
        return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)

    return is_mirror(root, root)


# Завдання 3 (Інвертувати бінарне дерево)
def invert_tree(root: TreeNode) -> TreeNode:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


# Завдання 4 (
def kth_smallest(root: TreeNode, k: int) -> int:
    stack = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
    return -1


# Завдання 5 
class Codec:
    def serialize(self, root: TreeNode) -> str:
        res = []

        def dfs(node):
            if not node:
                res.append("null")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(res)

    def deserialize(self, data: str) -> TreeNode:
        vals = iter(data.split(","))

        def dfs():
            val = next(vals)
            if val == "null":
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


# Завдання 6 
def max_path_sum(root: TreeNode) -> int:
    max_sum = float("-inf")

    def dfs(node: TreeNode) -> int:
        nonlocal max_sum
        if not node:
            return 0
        left_gain = max(dfs(node.left), 0)
        right_gain = max(dfs(node.right), 0)
        max_sum = max(max_sum, node.val + left_gain + right_gain)
        return node.val + max(left_gain, right_gain)

    dfs(root)
    return max_sum


# Завдання 7 
def min_camera_cover(root: TreeNode) -> int:
    cameras = 0

    def dfs(node: TreeNode) -> int:
        nonlocal cameras
        if not node:
            return 2
        left = dfs(node.left)
        right = dfs(node.right)
        if left == 0 or right == 0:
            cameras += 1
            return 1
        if left == 1 or right == 1:
            return 2
        return 0

    if dfs(root) == 0:
        cameras += 1
    return cameras


# Завдання 8 
def vertical_traversal(root: TreeNode) -> list[list[int]]:
    nodes = []

    def dfs(node: TreeNode, row: int, col: int):
        if not node:
            return
        nodes.append((col, row, node.val))
        dfs(node.left, row + 1, col - 1)
        dfs(node.right, row + 1, col + 1)

    dfs(root, 0, 0)
    nodes.sort()

    res = defaultdict(list)
    for col, row, val in nodes:
        res[col].append(val)
    return [res[c] for c in sorted(res)]


# Завдання 9
def recover_from_preorder(traversal: str) -> TreeNode:
    stack = []
    i = 0
    n = len(traversal)

    while i < n:
        depth = 0
        while i < n and traversal[i] == "-":
            depth += 1
            i += 1

        val = 0
        while i < n and traversal[i].isdigit():
            val = val * 10 + int(traversal[i])
            i += 1

        node = TreeNode(val)
        while len(stack) > depth:
            stack.pop()

        if stack:
            if not stack[-1].left:
                stack[-1].left = node
            else:
                stack[-1].right = node

        stack.append(node)

    return stack[0]
