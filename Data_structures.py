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
