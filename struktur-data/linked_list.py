"""
Singly Linked List
==================
Struktur data linier berbasis node yang saling menunjuk (pointer), bukan array.
Operasi: insert (depan/belakang), delete, search, traverse, reverse.
"""
from typing import Any, Optional


class Node:
    """Satu simpul: menyimpan data dan referensi ke simpul berikutnya."""
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional["Node"] = None


class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None

    def insert_depan(self, data: Any) -> None:
        """Sisip di awal. O(1)."""
        node = Node(data)
        node.next = self.head
        self.head = node

    def insert_belakang(self, data: Any) -> None:
        """Sisip di akhir. O(n)."""
        node = Node(data)
        if self.head is None:
            self.head = node
            return
        kursor = self.head
        while kursor.next:
            kursor = kursor.next
        kursor.next = node

    def hapus(self, data: Any) -> bool:
        """Hapus node pertama yang nilainya = data. O(n)."""
        kursor = self.head
        sebelum: Optional[Node] = None
        while kursor:
            if kursor.data == data:
                if sebelum is None:
                    self.head = kursor.next
                else:
                    sebelum.next = kursor.next
                return True
            sebelum, kursor = kursor, kursor.next
        return False

    def cari(self, data: Any) -> bool:
        """Cari keberadaan nilai. O(n)."""
        kursor = self.head
        while kursor:
            if kursor.data == data:
                return True
            kursor = kursor.next
        return False

    def reverse(self) -> None:
        """Balik arah linked list secara in-place. O(n)."""
        sebelum = None
        kursor = self.head
        while kursor:
            berikut = kursor.next
            kursor.next = sebelum
            sebelum = kursor
            kursor = berikut
        self.head = sebelum

    def to_list(self) -> list:
        hasil = []
        kursor = self.head
        while kursor:
            hasil.append(kursor.data)
            kursor = kursor.next
        return hasil


if __name__ == "__main__":
    ll = LinkedList()
    for x in [10, 20, 30]:
        ll.insert_belakang(x)
    ll.insert_depan(5)
    print("List         :", ll.to_list())     # [5, 10, 20, 30]
    print("Cari 20      :", ll.cari(20))       # True
    ll.hapus(20)
    print("Setelah hapus:", ll.to_list())      # [5, 10, 30]
    ll.reverse()
    print("Setelah reverse:", ll.to_list())    # [30, 10, 5]
