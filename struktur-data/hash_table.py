"""
Hash Table (Tabel Hash)
=======================
Pemetaan key -> value memakai fungsi hash. Tabrakan (collision) ditangani
dengan separate chaining (tiap bucket berisi list pasangan key-value).
Rata-rata: insert/get/delete O(1); worst case O(n) bila banyak tabrakan.
"""
from typing import Any, List, Optional, Tuple


class HashTable:
    def __init__(self, kapasitas: int = 8):
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.buckets: List[List[Tuple[Any, Any]]] = [[] for _ in range(kapasitas)]

    def _index(self, key: Any) -> int:
        return hash(key) % self.kapasitas

    def put(self, key: Any, value: Any) -> None:
        idx = self._index(key)
        bucket = self.buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:                 # update bila key sudah ada
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.jumlah += 1
        if self.jumlah / self.kapasitas > 0.7:   # jaga load factor
            self._resize()

    def get(self, key: Any) -> Optional[Any]:
        bucket = self.buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def hapus(self, key: Any) -> bool:
        bucket = self.buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.jumlah -= 1
                return True
        return False

    def _resize(self) -> None:
        """Gandakan kapasitas dan hash ulang seluruh entri."""
        lama = [pair for bucket in self.buckets for pair in bucket]
        self.kapasitas *= 2
        self.buckets = [[] for _ in range(self.kapasitas)]
        self.jumlah = 0
        for k, v in lama:
            self.put(k, v)

    def __len__(self) -> int:
        return self.jumlah


if __name__ == "__main__":
    ht = HashTable()
    ht.put("nama", "Nurin")
    ht.put("kota", "Pontianak")
    ht.put("profesi", "Software Developer")
    print("nama    ->", ht.get("nama"))
    print("kota    ->", ht.get("kota"))
    ht.put("kota", "Jakarta")            # update
    print("kota baru->", ht.get("kota"))
    ht.hapus("profesi")
    print("profesi ->", ht.get("profesi"))   # None
    print("jumlah entri:", len(ht))
