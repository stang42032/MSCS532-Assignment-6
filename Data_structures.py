"""
data_structures.py

Complete, from-scratch implementations (in Python) of:
- DynamicArray
- Matrix (built on DynamicArray)
- Stack (array-backed)
- Queue (circular-buffer array-backed)
- SinglyLinkedList
- Rooted tree (optional)

Includes small example usage & simple tests at the bottom.
This file is standalone and requires only the Python standard library.
"""

from typing import Any, Iterable, Optional, List, Callable


# ------------------------------
# Dynamic Array (resizable array)
# ------------------------------
class DynamicArray:
    """
    A simple dynamic array implementation that resizes by doubling.
    Provides: append, insert, delete, get, set, length, to_list.
    """

    def __init__(self, initial_capacity: int = 8):
        if initial_capacity <= 0:
            initial_capacity = 8
        self._capacity = initial_capacity
        self._size = 0
        self._data = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    def _resize(self, new_capacity: int):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def append(self, value: Any):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = value
        self._size += 1

    def insert(self, index: int, value: Any):
        if index < 0 or index > self._size:
            raise IndexError("Index out of bounds")
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        # shift right
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def delete(self, index: int) -> Any:
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        value = self._data[index]
        # shift left
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        # optional shrink
        if self._size > 0 and self._size <= self._capacity // 4:
            self._resize(max(self._capacity // 2, 8))
        return value

    def get(self, index: int) -> Any:
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        return self._data[index]

    def set(self, index: int, value: Any):
        if index < 0 or index >= self._size:
            raise IndexError("Index out of bounds")
        self._data[index] = value

    def to_list(self) -> List[Any]:
        return [self._data[i] for i in range(self._size)]

    def __repr__(self):
        return f"DynamicArray({self.to_list()})"


# ------------------------------
# Matrix (2D array)
# ------------------------------
class Matrix:
    """
    Simple row-major 2D matrix built on DynamicArray(s). Supports:
    - get(r,c), set(r,c,value)
    - insert_row, delete_row, insert_col, delete_col (basic)
    """

    def __init__(self, rows: int, cols: int, fill: Any = None):
        if rows < 0 or cols < 0:
            raise ValueError("rows and cols must be non-negative")
        self.rows = rows
        self.cols = cols
        # store as single DynamicArray of rows, each row is a Python list for simplicity
        self._data = DynamicArray(max(1, rows))
        for _ in range(rows):
            # use plain Python list for each row's storage (could use DynamicArray too)
            self._data.append([fill] * cols)

    def get(self, r: int, c: int) -> Any:
        self._check_bounds(r, c)
        return self._data.get(r)[c]

    def set(self, r: int, c: int, value: Any):
        self._check_bounds(r, c)
        self._data.get(r)[c] = value

    def _check_bounds(self, r: int, c: int):
        if r < 0 or r >= self.rows or c < 0 or c >= self.cols:
            raise IndexError("Matrix index out of bounds")

    def insert_row(self, index: int, row_values: Optional[Iterable] = None):
        if index < 0 or index > self.rows:
            raise IndexError("Row index out of bounds")
        if row_values is None:
            row_values = [None] * self.cols
        row_list = list(row_values)
        if len(row_list) != self.cols:
            raise ValueError("Row length must equal number of columns")
        self._data.insert(index, row_list)
        self.rows += 1

    def delete_row(self, index: int):
        if index < 0 or index >= self.rows:
            raise IndexError("Row index out of bounds")
        self._data.delete(index)
        self.rows -= 1

    def insert_col(self, index: int, col_values: Optional[Iterable] = None):
        if index < 0 or index > self.cols:
            raise IndexError("Column index out of bounds")
        if col_values is None:
            col_values = [None] * self.rows
        col_list = list(col_values)
        if len(col_list) != self.rows:
            raise ValueError("Column length must equal number of rows")
        for r in range(self.rows):
            row = self._data.get(r)
            row.insert(index, col_list[r])
        self.cols += 1

    def delete_col(self, index: int):
        if index < 0 or index >= self.cols:
            raise IndexError("Column index out of bounds")
        for r in range(self.rows):
            row = self._data.get(r)
            del row[index]
        self.cols -= 1

    def to_list(self) -> List[List[Any]]:
        return [list(self._data.get(r)) for r in range(self.rows)]

    def __repr__(self):
        return f"Matrix({self.to_list()})"


# ------------------------------
# Stack (array-backed)
# ------------------------------
class Stack:
    """
    LIFO stack implemented on DynamicArray. O(1) amortized push/pop.
    """

    def __init__(self):
        self._arr = DynamicArray()

    def push(self, value: Any):
        self._arr.append(value)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._arr.delete(len(self._arr) - 1)

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._arr.get(len(self._arr) - 1)

    def is_empty(self) -> bool:
        return len(self._arr) == 0

    def size(self) -> int:
        return len(self._arr)

    def to_list(self) -> List[Any]:
        return self._arr.to_list()

    def __repr__(self):
        return f"Stack(top-> {self.to_list()[::-1]})"


# ------------------------------
# Queue (circular buffer array-backed)
# ------------------------------
class Queue:
    """
    FIFO queue using a circular buffer implemented on a Python list.
    Resizes by doubling when full and halves when underutilized.
    """

    def __init__(self, initial_capacity: int = 8):
        self._capacity = max(8, initial_capacity)
        self._data = [None] * self._capacity
        self._head = 0
        self._tail = 0
        self._size = 0

    def enqueue(self, value: Any):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._tail] = value
        self._tail = (self._tail + 1) % self._capacity
        self._size += 1

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        if 0 < self._size <= self._capacity // 4 and self._capacity > 8:
            self._resize(max(self._capacity // 2, 8))
        return value

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek from empty queue")
        return self._data[self._head]

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def _resize(self, new_capacity: int):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self._capacity]
        self._data = new_data
        self._capacity = new_capacity
        self._head = 0
        self._tail = self._size

    def to_list(self) -> List[Any]:
        return [self._data[(self._head + i) % self._capacity] for i in range(self._size)]

    def __repr__(self):
        return f"Queue(front-> {self.to_list()})"


# ------------------------------
# Singly Linked List
# ------------------------------
class ListNode:
    def __init__(self, value: Any):
        self.value = value
        self.next: Optional[ListNode] = None

    def __repr__(self):
        return f"ListNode({self.value})"


class SinglyLinkedList:
    """
    Simple singly linked list with head & tail for O(1) append.
    Supports:
    - insert_head, insert_tail
    - insert_after(value_to_find, new_value)
    - delete(value) (first occurrence)
    - find(value)
    - traverse (apply function) & to_list
    """

    def __init__(self):
        self.head: Optional[ListNode] = None
        self.tail: Optional[ListNode] = None
        self._size = 0

    def insert_head(self, value: Any):
        node = ListNode(value)
        node.next = self.head
        self.head = node
        if self.tail is None:
            self.tail = node
        self._size += 1

    def insert_tail(self, value: Any):
        node = ListNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def insert_after(self, target_value: Any, new_value: Any) -> bool:
        cur = self.head
        while cur:
            if cur.value == target_value:
                node = ListNode(new_value)
                node.next = cur.next
                cur.next = node
                if cur == self.tail:
                    self.tail = node
                self._size += 1
                return True
            cur = cur.next
        return False

    def delete(self, value: Any) -> bool:
        prev = None
        cur = self.head
        while cur:
            if cur.value == value:
                if prev is None:
                    # deleting head
                    self.head = cur.next
                    if self.head is None:
                        self.tail = None
                else:
                    prev.next = cur.next
                    if prev.next is None:
                        self.tail = prev
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def find(self, value: Any) -> Optional[ListNode]:
        cur = self.head
        while cur:
            if cur.value == value:
                return cur
            cur = cur.next
        return None

    def traverse(self, fn: Callable[[Any], None]):
        cur = self.head
        while cur:
            fn(cur.value)
            cur = cur.next

    def to_list(self) -> List[Any]:
        result = []
        cur = self.head
        while cur:
            result.append(cur.value)
            cur = cur.next
        return result

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"SinglyLinkedList({self.to_list()})"


# ------------------------------
# Rooted Tree (optional)
# ------------------------------
class TreeNode:
    """
    Simple rooted tree node with a list of children (not binary-specific).
    """

    def __init__(self, value: Any):
        self.value = value
        self.children: List[TreeNode] = []

    def add_child(self, child_node: "TreeNode"):
        self.children.append(child_node)

    def remove_child(self, child_node: "TreeNode") -> bool:
        try:
            self.children.remove(child_node)
            return True
        except ValueError:
            return False

    def traverse_preorder(self, visit: Callable[[Any], None]):
        visit(self.value)
        for c in self.children:
            c.traverse_preorder(visit)

    def __repr__(self):
        return f"TreeNode({self.value})"


# ------------------------------
# Example usage (simple tests)
# ------------------------------
if __name__ == "__main__":
    print("=== DynamicArray ===")
    arr = DynamicArray()
    for i in range(10):
        arr.append(i)
    print("After append 0..9:", arr)
    arr.insert(5, 99)
    print("After insert 99 at index 5:", arr)
    removed = arr.delete(2)
    print("Removed at index 2:", removed, "->", arr)
    print("Get index 4:", arr.get(4))
    arr.set(4, 77)
    print("After set index 4 to 77:", arr)

    print("\n=== Matrix ===")
    m = Matrix(3, 4, fill=0)
    m.set(1, 2, 42)
    print("Matrix:", m)
    m.insert_row(2, [1, 2, 3, 4])
    print("After inserting row at index 2:", m)
    m.insert_col(1, [9, 9, 9, 9])
    print("After inserting column at index 1:", m)

    print("\n=== Stack ===")
    s = Stack()
    s.push("a")
    s.push("b")
    s.push("c")
    print("Stack:", s)
    print("pop:", s.pop(), "peek:", s.peek())

    print("\n=== Queue ===")
    q = Queue()
    for ch in ["a", "b", "c", "d"]:
        q.enqueue(ch)
    print("Queue:", q)
    print("dequeue:", q.dequeue())
    q.enqueue("e")
    print("Queue after enqueue e:", q)

    print("\n=== SinglyLinkedList ===")
    l = SinglyLinkedList()
    l.insert_tail(1)
    l.insert_tail(2)
    l.insert_head(0)
    l.insert_after(1, 1.5)
    print("Linked list:", l)
    l.delete(1.5)
    print("After deletion:", l)

    print("\n=== Tree ===")
    root = TreeNode("root")
    a = TreeNode("a")
    b = TreeNode("b")
    root.add_child(a)
    root.add_child(b)
    a.add_child(TreeNode("a1"))
    a.add_child(TreeNode("a2"))
    print("Preorder traversal:", end=" ")
    root.traverse_preorder(lambda x: print(x, end=" "))
    print()

