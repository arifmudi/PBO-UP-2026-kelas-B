# Praktikum P06 - Pemrograman Berorientasi Objek

**Nama:** M. Aqil Syafiq
**NIM:** 2555201010
**Topik:** Inheritance dan Method Overriding

## Deskripsi
Tugas P06 berisi pengembangan proyek SIPALA dan Tugas 2 berupa hierarki kelas Pegawai.

## 1. Proyek SIPALA
Kelas induk `AlatTani` memiliki tiga kelas turunan: `Traktor`, `PompaAir`, dan `Perontok`. Setiap kelas turunan memiliki karakteristik dan perhitungan biaya sewa masing-masing. Metode `dari_baris_csv` tersedia pada ketiga kelas turunan.

## 2. Tugas 2 - Hierarki Pegawai
- `Pegawai`: kelas induk yang menghitung gaji berdasarkan jumlah hari kerja.
- `PegawaiLapangan`: menambahkan tunjangan transport per hari.
- `PegawaiPenyuluh`: menambahkan insentif kelompok binaan.
- `PegawaiStruktural`: membatasi jumlah hari pembayaran.

Kelas induk menerapkan `__str__`, `__repr__`, `__eq__`, dan `__hash__`. Identitas pegawai berdasarkan NIP.

## 3. Pengujian
Jalankan perintah berikut dari folder tugas P06:

```powershell
python -m pytest -v
python -m mypy
python -m ruff check src tests
python periksa_pbo.py src --profil p06
```

## 4. Hasil Pemeriksaan Terakhir
- Pytest: 112 passed.
- Mypy: 21 source files tanpa masalah.
- Ruff: All checks passed.
- Checker P06: LOLOS.
- Kelas ditemukan: 12.

Hasil tersebut merupakan hasil pemeriksaan terakhir sebelum dokumentasi dibuat.
