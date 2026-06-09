"""
Binary Search Tree (BST)
========================
Pohon biner dengan aturan: subtree kiri < node < subtree kanan.
Insert/search/delete: O(log n) rata-rata, O(n) bila pohon tidak seimbang.
"""
from typing import Any, List, Optional


class TreeNode:
    def __init__(self, data: Any):
        self.data = data
        self.kiri: Optional["TreeNode"] = None
        self.kanan: Optional["TreeNode"] = None


class BST:
    def __init__(self):
        self.root: Optional[TreeNode] = None

    def insert(self, data: Any) -> None:
        self.root = self._insert(self.root, data)

    def _insert(self, node: Optional[TreeNode], data: Any) -> TreeNode:
        if node is None:
            return TreeNode(data)
        if data < node.data:
            node.kiri = self._insert(node.kiri, data)
        elif data > node.data:
            node.kanan = self._insert(node.kanan, data)
        return node  # nilai duplikat diabaikan

    def cari(self, data: Any) -> bool:
        node = self.root
        while node:
            if data == node.data:
                return True
            node = node.kiri if data < node.data else node.kanan
        return False

    def inorder(self) -> List[Any]:
        """Traversal inorder menghasilkan nilai TERURUT menaik."""
        hasil: List[Any] = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node: Optional[TreeNode], hasil: List[Any]) -> None:
        if node:
            self._inorder(node.kiri, hasil)
            hasil.append(node.data)
            self._inorder(node.kanan, hasil)

    def tinggi(self, node: Optional[TreeNode] = "root") -> int:
        """Tinggi pohon (jumlah level)."""
        if node == "root":
            node = self.root
        if node is None:
            return 0
        return 1 + max(self.tinggi(node.kiri), self.tinggi(node.kanan))


if __name__ == "__main__":
    bst = BST()
    for x in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(x)
    print("Inorder (terurut):", bst.inorder())   # [20,30,40,50,60,70,80]
    print("Cari 40 :", bst.cari(40))              # True
    print("Cari 100:", bst.cari(100))             # False
    print("Tinggi  :", bst.tinggi())              # 3
