"""
Stack & Queue
=============
- Stack : Last In First Out (LIFO).  Contoh: undo, call stack, evaluasi ekspresi.
- Queue : First In First Out (FIFO). Contoh: antrian cetak, antrian notifikasi.
Semua operasi inti O(1).
"""
from collections import deque
from typing import Any


class Stack:
    """Tumpukan LIFO."""
    def __init__(self):
        self._data: list = []

    def push(self, item: Any) -> None:
        self._data.append(item)

    def pop(self) -> Any:
        if self.kosong():
            raise IndexError("Stack kosong")
        return self._data.pop()

    def peek(self) -> Any:
        if self.kosong():
            raise IndexError("Stack kosong")
        return self._data[-1]

    def kosong(self) -> bool:
        return len(self._data) == 0

    def __len__(self) -> int:
        return len(self._data)


class Queue:
    """Antrian FIFO. Memakai deque agar dequeue O(1)."""
    def __init__(self):
        self._data: deque = deque()

    def enqueue(self, item: Any) -> None:
        self._data.append(item)

    def dequeue(self) -> Any:
        if self.kosong():
            raise IndexError("Queue kosong")
        return self._data.popleft()

    def peek(self) -> Any:
        if self.kosong():
            raise IndexError("Queue kosong")
        return self._data[0]

    def kosong(self) -> bool:
        return len(self._data) == 0

    def __len__(self) -> int:
        return len(self._data)


def cek_kurung_seimbang(ekspresi: str) -> bool:
    """Contoh penerapan Stack: validasi pasangan kurung. O(n)."""
    pasangan = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in ekspresi:
        if ch in "([{":
            stack.push(ch)
        elif ch in ")]}":
            if stack.kosong() or stack.pop() != pasangan[ch]:
                return False
    return stack.kosong()


if __name__ == "__main__":
    s = Stack()
    for x in [1, 2, 3]:
        s.push(x)
    print("Stack pop:", s.pop(), s.pop())      # 3 2

    q = Queue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    print("Queue dequeue:", q.dequeue(), q.dequeue())  # 1 2

    print("Kurung '(a[b]{c})' seimbang? ", cek_kurung_seimbang("(a[b]{c})"))  # True
    print("Kurung '(a[b)c]'  seimbang? ", cek_kurung_seimbang("(a[b)c]"))     # False
