"""
Prinsip SOLID
=============
Lima prinsip desain berorientasi objek untuk kode yang mudah dirawat:

S - Single Responsibility : satu kelas, satu tanggung jawab.
O - Open/Closed           : terbuka untuk ekstensi, tertutup untuk modifikasi.
L - Liskov Substitution   : subclass bisa menggantikan superclass tanpa merusak.
I - Interface Segregation : antarmuka kecil & spesifik lebih baik dari satu besar.
D - Dependency Inversion  : bergantung pada abstraksi, bukan implementasi konkret.
"""
from abc import ABC, abstractmethod
from typing import List


# S — Single Responsibility: pemisahan tanggung jawab
class Invoice:
    def __init__(self, item: List[int]):
        self.item = item

    def total(self) -> int:
        return sum(self.item)


class InvoicePrinter:
    """Tanggung jawab cetak dipisah dari Invoice (yang hanya mengurus data)."""
    @staticmethod
    def cetak(invoice: Invoice) -> str:
        return f"Total tagihan: Rp{invoice.total():,}"


# O — Open/Closed + L — Liskov: tambah bentuk baru tanpa ubah fungsi luas()
class Bentuk(ABC):
    @abstractmethod
    def luas(self) -> float: ...


class Persegi(Bentuk):
    def __init__(self, sisi: float):
        self.sisi = sisi

    def luas(self) -> float:
        return self.sisi ** 2


class Lingkaran(Bentuk):
    def __init__(self, r: float):
        self.r = r

    def luas(self) -> float:
        return 3.14159 * self.r ** 2


def total_luas(bentuk: List[Bentuk]) -> float:
    # Tidak perlu diubah saat ada bentuk baru (Open/Closed).
    # Semua subclass bisa menggantikan Bentuk (Liskov).
    return sum(b.luas() for b in bentuk)


# I — Interface Segregation: antarmuka kecil dan fokus
class BisaCetak(ABC):
    @abstractmethod
    def cetak(self) -> str: ...


class BisaScan(ABC):
    @abstractmethod
    def scan(self) -> str: ...


class PrinterSederhana(BisaCetak):
    """Hanya mengimplementasikan yang dibutuhkan, tidak dipaksa method scan."""
    def cetak(self) -> str:
        return "mencetak..."


# D — Dependency Inversion: bergantung pada abstraksi
class Penyimpanan(ABC):
    @abstractmethod
    def simpan(self, data: str) -> None: ...


class PenyimpananLokal(Penyimpanan):
    def simpan(self, data: str) -> None:
        print(f"Simpan ke disk lokal: {data}")


class PenyimpananCloud(Penyimpanan):
    def simpan(self, data: str) -> None:
        print(f"Simpan ke cloud: {data}")


class LayananBackup:
    """Bergantung pada abstraksi Penyimpanan, bukan kelas konkret."""
    def __init__(self, penyimpanan: Penyimpanan):
        self.penyimpanan = penyimpanan

    def jalankan(self, data: str) -> None:
        self.penyimpanan.simpan(data)


if __name__ == "__main__":
    inv = Invoice([20_000, 35_000, 15_000])
    print(InvoicePrinter.cetak(inv))

    print("Total luas:", total_luas([Persegi(4), Lingkaran(3)]))

    print(PrinterSederhana().cetak())

    # Dependency Inversion: ganti implementasi tanpa ubah LayananBackup
    LayananBackup(PenyimpananLokal()).jalankan("data-A")
    LayananBackup(PenyimpananCloud()).jalankan("data-B")
