ur.next = SNode(value)

    def insert_after(self, target, value):
        cur = self.head
        while cur:
            if cur.value == target:
                new_node = SNode(value)
                new_node.next = cur.next
                cur.next = new_node
                return
            cur = cur.next
        print("not found")

    def insert_before(self, target, value):
        if not self.head:
            print("list is empty")
            return
        if self.head.value == target:
            self.push_front(value)
            return
        cur = self.head
        while cur.next:
            if cur.next.value == target:
                new_node = SNode(value)
                new_node.next = cur.next
                cur.next = new_node
                return
            cur = cur.next
        print("not found")


# ================= Graph =================

def bfs(graph, start):
    q = [start]
    seen = set([start])
    while q:
        v = q.pop(0)
        for adj in graph[v]:
            if adj not in seen:
                seen.add(adj)
                q.append(adj)
    return seen


def dfs(graph, node, visited):
    visited[node] = True
    for adj in graph[node]:
        if not visited[adj]:
            dfs(graph, adj, visited)


# ================= Sorting =================

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


# ================= Tree =================

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def leaf_count(root):
    if not root:
        return 0
    if not root.left and not root.right:
        return 1
    return leaf_count(root.left) + leaf_count(root.right)


def one_degree_count(root):
    if not root:
        return 0
    if (root.left is None) != (root.right is None):
        return 1
    return one_degree_count(root.left) + one_degree_count(root.right)


def two_degree_count(root):
    if not root:
        return 0
    if root.left and root.right:
        return 1
    return two_degree_count(root.left) + two_degree_count(root.right)


def tree_sum(root):
    if not root:
        return 0
    return root.value + tree_sum(root.left) + tree_sum(root.right)


def node_count(root):
    if not root:
        return 0
    return 1 + node_count(root.left) + node_count(root.right)


def tree_search(root, target):
    if not root:
        return False
    if root.value == target:
        return True
    return tree_search(root.left, target) or tree_search(root.right, target)


def max_value(root):
    if not root:
        return float("-inf")
    return max(root.value, max_value(root.left), max_value(root.right))


# ================= Stack =================

class Stack:
    def __init__(self, capacity=1000):
        self.items = []
        self.capacity = capacity

    def push(self, value):
        if len(self.items) >= self.capacity:
            print("stack is full")
            return
        self.items.append(value)

    def pop(self):
        if not self.items:
            print("stack is empty")
            return
        return self.items.pop()

    def top(self):
        if not self.items:
            print("stack is empty")
            return
        return self.items[-1]

    def search(self, value):
        for i, v in enumerate(self.items):
            if v == value:
                print(i)


# ================= Fibonacci =================

def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

    # ====== Test Doubly Linked List ======
dll = DoublyLinkedList()
dll.add_first(10)
dll.add_last(20)
dll.add_after(10, 15)

cur = dll.start
while cur:
    print(cur.value)
    cur = cur.next