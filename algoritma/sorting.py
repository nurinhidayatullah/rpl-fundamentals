"""
Algoritma Pengurutan (Sorting)
==============================
Implementasi beberapa algoritma sorting klasik beserta analisis kompleksitasnya.

Ringkasan kompleksitas waktu:
    - Bubble Sort     : O(n^2)  worst/average, O(n) best (sudah terurut)
    - Selection Sort  : O(n^2)  semua kasus
    - Insertion Sort  : O(n^2)  worst/average, O(n) best
    - Merge Sort      : O(n log n) semua kasus, butuh O(n) memori tambahan
    - Quick Sort      : O(n log n) average, O(n^2) worst (pivot buruk)
"""
from typing import List


def bubble_sort(data: List[int]) -> List[int]:
    """Bandingkan elemen bersebelahan dan tukar bila terbalik. O(n^2)."""
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        tertukar = False
        # Setiap iterasi, elemen terbesar "menggelembung" ke kanan
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                tertukar = True
        if not tertukar:  # optimasi: berhenti bila tidak ada penukaran
            break
    return arr


def selection_sort(data: List[int]) -> List[int]:
    """Cari elemen terkecil lalu tempatkan di depan. O(n^2)."""
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        idx_min = i
        for j in range(i + 1, n):
            if arr[j] < arr[idx_min]:
                idx_min = j
        arr[i], arr[idx_min] = arr[idx_min], arr[i]
    return arr


def insertion_sort(data: List[int]) -> List[int]:
    """Sisipkan tiap elemen ke posisi yang tepat di bagian terurut. O(n^2)."""
    arr = data.copy()
    for i in range(1, len(arr)):
        kunci = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > kunci:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = kunci
    return arr


def merge_sort(data: List[int]) -> List[int]:
    """Divide and conquer: bagi dua, urutkan, gabung. O(n log n)."""
    if len(data) <= 1:
        return data.copy()
    tengah = len(data) // 2
    kiri = merge_sort(data[:tengah])
    kanan = merge_sort(data[tengah:])
    return _merge(kiri, kanan)


def _merge(kiri: List[int], kanan: List[int]) -> List[int]:
    """Gabungkan dua list terurut menjadi satu list terurut."""
    hasil: List[int] = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        if kiri[i] <= kanan[j]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


def quick_sort(data: List[int]) -> List[int]:
    """Divide and conquer berbasis pivot. O(n log n) rata-rata."""
    if len(data) <= 1:
        return data.copy()
    pivot = data[len(data) // 2]
    kecil = [x for x in data if x < pivot]
    sama = [x for x in data if x == pivot]
    besar = [x for x in data if x > pivot]
    return quick_sort(kecil) + sama + quick_sort(besar)


if __name__ == "__main__":
    contoh = [5, 2, 9, 1, 5, 6, 3]
    print("Data awal     :", contoh)
    print("Bubble sort   :", bubble_sort(contoh))
    print("Selection sort:", selection_sort(contoh))
    print("Insertion sort:", insertion_sort(contoh))
    print("Merge sort    :", merge_sort(contoh))
    print("Quick sort    :", quick_sort(contoh))
