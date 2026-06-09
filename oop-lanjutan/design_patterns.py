"""
Design Patterns (Pola Desain)
=============================
Solusi baku untuk masalah desain yang berulang. Empat pola umum:
1. Factory    : pusatkan pembuatan objek.
2. Strategy   : algoritma dapat ditukar saat runtime.
3. Observer   : objek memberi tahu pengamat saat keadaan berubah.
4. Repository : abstraksi akses data dari logika bisnis.
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional


# --- 1. FACTORY PATTERN -------------------------------------------------------
class Notifikasi(ABC):
    @abstractmethod
    def kirim(self, pesan: str) -> str: ...


class NotifEmail(Notifikasi):
    def kirim(self, pesan: str) -> str:
        return f"[Email] {pesan}"


class NotifWhatsApp(Notifikasi):
    def kirim(self, pesan: str) -> str:
        return f"[WhatsApp] {pesan}"


class NotifikasiFactory:
    @staticmethod
    def buat(jenis: str) -> Notifikasi:
        mapping = {"email": NotifEmail, "wa": NotifWhatsApp}
        if jenis not in mapping:
            raise ValueError(f"Jenis notifikasi tidak dikenal: {jenis}")
        return mapping[jenis]()


# --- 2. STRATEGY PATTERN ------------------------------------------------------
class StrategiDiskon(ABC):
    @abstractmethod
    def hitung(self, total: int) -> int: ...


class TanpaDiskon(StrategiDiskon):
    def hitung(self, total: int) -> int:
        return total


class DiskonPersen(StrategiDiskon):
    def __init__(self, persen: float):
        self.persen = persen

    def hitung(self, total: int) -> int:
        return int(total * (1 - self.persen / 100))


class Keranjang:
    """Strategi diskon dapat diganti tanpa mengubah kelas ini."""
    def __init__(self, strategi: StrategiDiskon):
        self.strategi = strategi
        self.total = 0

    def set_strategi(self, strategi: StrategiDiskon) -> None:
        self.strategi = strategi

    def bayar(self) -> int:
        return self.strategi.hitung(self.total)


# --- 3. OBSERVER PATTERN ------------------------------------------------------
class Observer(ABC):
    @abstractmethod
    def update(self, status: str) -> None: ...


class PelangganObserver(Observer):
    def __init__(self, nama: str):
        self.nama = nama
        self.notifikasi: List[str] = []

    def update(self, status: str) -> None:
        self.notifikasi.append(f"{self.nama} diberi tahu: status = {status}")


class Pesanan:
    """Subject: memberi tahu semua observer saat status berubah."""
    def __init__(self):
        self._observers: List[Observer] = []
        self._status = "dibuat"

    def langganan(self, obs: Observer) -> None:
        self._observers.append(obs)

    def set_status(self, status: str) -> None:
        self._status = status
        for obs in self._observers:
            obs.update(status)


# --- 4. REPOSITORY PATTERN ----------------------------------------------------
class UserRepository(ABC):
    @abstractmethod
    def simpan(self, user_id: int, nama: str) -> None: ...
    @abstractmethod
    def ambil(self, user_id: int) -> Optional[str]: ...


class InMemoryUserRepository(UserRepository):
    """Implementasi penyimpanan di memori; bisa diganti DB tanpa ubah pemanggil."""
    def __init__(self):
        self._data: Dict[int, str] = {}

    def simpan(self, user_id: int, nama: str) -> None:
        self._data[user_id] = nama

    def ambil(self, user_id: int) -> Optional[str]:
        return self._data.get(user_id)


if __name__ == "__main__":
    # Factory
    print(NotifikasiFactory.buat("wa").kirim("Pesanan diterima"))

    # Strategy
    keranjang = Keranjang(TanpaDiskon())
    keranjang.total = 100_000
    print("Tanpa diskon :", keranjang.bayar())
    keranjang.set_strategi(DiskonPersen(20))
    print("Diskon 20%   :", keranjang.bayar())

    # Observer
    pesanan = Pesanan()
    andi = PelangganObserver("Andi")
    pesanan.langganan(andi)
    pesanan.set_status("dikirim")
    print(andi.notifikasi[0])

    # Repository
    repo = InMemoryUserRepository()
    repo.simpan(1, "Nurin")
    print("User 1:", repo.ambil(1))
