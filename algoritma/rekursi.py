"""
Rekursi (Recursion)
===================
Fungsi yang memanggil dirinya sendiri, dengan basis (base case) sebagai
penghenti. Cocok untuk masalah yang dapat dipecah menjadi sub-masalah serupa.
"""
from __future__ import annotations


def faktorial(n: int) -> int:
    """n! = n x (n-1)!  Basis: 0! = 1. O(n)."""
    if n < 0:
        raise ValueError("Faktorial tidak terdefinisi untuk bilangan negatif")
    if n <= 1:               # base case
        return 1
    return n * faktorial(n - 1)


def fibonacci(n: int) -> int:
    """Suku ke-n Fibonacci. Versi naif O(2^n) — untuk demonstrasi rekursi."""
    if n < 2:                # base case: fib(0)=0, fib(1)=1
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def fibonacci_memo(n: int, memo: dict | None = None) -> int:
    """Fibonacci dengan memoization. O(n) — contoh optimasi rekursi."""
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


def gcd(a: int, b: int) -> int:
    """Faktor Persekutuan Terbesar (algoritma Euclid). O(log(min(a,b)))."""
    if b == 0:               # base case
        return a
    return gcd(b, a % b)


def tower_of_hanoi(n: int, asal: str, bantu: str, tujuan: str) -> list[str]:
    """Kembalikan urutan langkah memindahkan n cakram. O(2^n) langkah."""
    if n == 1:
        return [f"Pindahkan cakram 1 dari {asal} ke {tujuan}"]
    langkah = tower_of_hanoi(n - 1, asal, tujuan, bantu)
    langkah.append(f"Pindahkan cakram {n} dari {asal} ke {tujuan}")
    langkah += tower_of_hanoi(n - 1, bantu, asal, tujuan)
    return langkah


if __name__ == "__main__":
    print("Faktorial 5     :", faktorial(5))
    print("Fibonacci 10    :", fibonacci(10))
    print("Fibonacci memo 30:", fibonacci_memo(30))
    print("GCD(48, 18)     :", gcd(48, 18))
    print("Tower of Hanoi (3 cakram):")
    for l in tower_of_hanoi(3, "A", "B", "C"):
        print("  -", l)
