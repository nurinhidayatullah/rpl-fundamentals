"""
Algoritma Pencarian (Searching)
===============================
    - Linear Search : O(n)      — cek satu per satu, tidak perlu data terurut
    - Binary Search : O(log n)  — membagi dua ruang pencarian, WAJIB data terurut
"""
from typing import List, Optional


def linear_search(data: List[int], target: int) -> Optional[int]:
    """Periksa setiap elemen berurutan. Kembalikan indeks atau None. O(n)."""
    for i, nilai in enumerate(data):
        if nilai == target:
            return i
    return None


def binary_search(data: List[int], target: int) -> Optional[int]:
    """Pencarian pada data TERURUT dengan membagi dua ruang. O(log n)."""
    kiri, kanan = 0, len(data) - 1
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if data[tengah] == target:
            return tengah
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return None


def binary_search_rekursif(data: List[int], target: int,
                           kiri: int = 0, kanan: Optional[int] = None) -> Optional[int]:
    """Versi rekursif dari binary search."""
    if kanan is None:
        kanan = len(data) - 1
    if kiri > kanan:
        return None
    tengah = (kiri + kanan) // 2
    if data[tengah] == target:
        return tengah
    elif data[tengah] < target:
        return binary_search_rekursif(data, target, tengah + 1, kanan)
    else:
        return binary_search_rekursif(data, target, kiri, tengah - 1)


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    print("Data (terurut):", data)
    print("Linear search 7 ->", linear_search(data, 7))
    print("Binary search 7 ->", binary_search(data, 7))
    print("Binary rekursif 11 ->", binary_search_rekursif(data, 11))
    print("Cari 8 (tidak ada) ->", binary_search(data, 8))
