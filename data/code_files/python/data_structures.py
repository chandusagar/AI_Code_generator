"""Sample: Stack and Queue implementations."""
from collections import deque


class Stack:
    def __init__(self):
        self._data = []

    def push(self, item): self._data.append(item)
    def pop(self): return self._data.pop()
    def peek(self): return self._data[-1]
    def is_empty(self): return len(self._data) == 0
    def __len__(self): return len(self._data)


class Queue:
    def __init__(self):
        self._data = deque()

    def enqueue(self, item): self._data.append(item)
    def dequeue(self): return self._data.popleft()
    def is_empty(self): return len(self._data) == 0
    def __len__(self): return len(self._data)
