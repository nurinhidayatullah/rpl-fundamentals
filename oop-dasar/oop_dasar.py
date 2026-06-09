"""
Pemrograman Berorientasi Objek — Konsep Dasar
=============================================
Empat pilar OOP, didemonstrasikan dengan domain sederhana "layanan perawatan
sepatu" (terinspirasi dari produk yang pernah saya kerjakan).

1. ENCAPSULATION  : sembunyikan data internal, akses lewat method terkontrol.
2. INHERITANCE     : kelas turunan mewarisi sifat kelas induk.
3. POLYMORPHISM    : method sama berperilaku beda sesuai kelasnya.
4. ABSTRACTION     : sembunyikan detail implementasi di balik antarmuka abstrak.
"""
from __future__ import annotations   # kompatibel Python 3.8 (list[...] sebagai hint)

from abc import ABC, abstractmethod


# --- 1. ENCAPSULATION ---------------------------------------------------------
class Pelanggan:
    """Data saldo disembunyikan (atribut privat) dan hanya diubah via method."""
    def __init__(self, nama: str, saldo: int = 0):
        self.nama = nama
        self.__saldo = saldo            # privat (name mangling)

    def top_up(self, jumlah: int) -> None:
        if jumlah <= 0:
            raise ValueError("Jumlah top-up harus positif")
        self.__saldo += jumlah

    def bayar(self, jumlah: int) -> bool:
        if jumlah > self.__saldo:
            return False                # tolak bila saldo kurang
        self.__saldo -= jumlah
        return True

    @property
    def saldo(self) -> int:             # getter read-only
        return self.__saldo


# --- 4. ABSTRACTION -----------------------------------------------------------
class Layanan(ABC):
    """Kelas abstrak: mendefinisikan kontrak tanpa implementasi konkret."""
    def __init__(self, nama: str):
        self.nama = nama

    @abstractmethod
    def harga(self) -> int:
        """Wajib diimplementasikan tiap layanan turunan."""
        ...

    def deskripsi(self) -> str:
        return f"{self.nama} - Rp{self.harga():,}"


# --- 2. INHERITANCE + 3. POLYMORPHISM ----------------------------------------
class CuciReguler(Layanan):
    def __init__(self):
        super().__init__("Cuci Reguler")

    def harga(self) -> int:             # implementasi spesifik (polymorphism)
        return 35_000


class CuciPremium(Layanan):
    def __init__(self):
        super().__init__("Cuci Premium")

    def harga(self) -> int:
        return 75_000


class Reparasi(Layanan):
    def __init__(self, tingkat_kerumitan: int):
        super().__init__("Reparasi")
        self.tingkat_kerumitan = tingkat_kerumitan

    def harga(self) -> int:
        return 50_000 * self.tingkat_kerumitan


def total_tagihan(daftar: list[Layanan]) -> int:
    """Polymorphism: memanggil .harga() tanpa peduli kelas konkretnya."""
    return sum(layanan.harga() for layanan in daftar)


if __name__ == "__main__":
    # Encapsulation
    p = Pelanggan("Nurin", saldo=200_000)
    p.top_up(50_000)
    print("Saldo:", p.saldo)            # 250000

    # Inheritance + Polymorphism + Abstraction
    pesanan: list[Layanan] = [CuciReguler(), CuciPremium(), Reparasi(2)]
    for layanan in pesanan:
        print(" -", layanan.deskripsi())
    total = total_tagihan(pesanan)
    print("Total tagihan: Rp{:,}".format(total))
    print("Pembayaran berhasil:", p.bayar(total))      # True (saldo cukup)
    print("Sisa saldo:", p.saldo)
    print("Coba bayar Rp1.000.000 (saldo kurang):", p.bayar(1_000_000))  # False (ditolak guard)
