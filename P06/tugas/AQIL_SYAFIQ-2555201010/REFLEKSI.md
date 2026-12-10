# Refleksi Praktikum P06

## 1. Hal yang Dipelajari

Pada praktikum P06, saya mempelajari konsep pewarisan (inheritance) dan penimpaan metode (method overriding) dalam pemrograman berorientasi objek.

Saya memahami bahwa kelas induk dapat menyediakan atribut dan perilaku dasar, sedangkan kelas turunan dapat menambahkan atribut khusus atau menyesuaikan perilaku sesuai kebutuhannya.

Saya juga mempelajari penggunaan `super().__init__()` untuk memanggil konstruktor kelas induk dan `super()` untuk menggunakan perilaku kelas induk ketika melakukan penimpaan metode.

## 2. Pengerjaan Hierarki SIPALA

Pada proyek SIPALA, saya mengembangkan kelas induk `AlatTani` dan kelas turunannya:

- `Traktor`
- `PompaAir`
- `Perontok`

Setiap kelas turunan memiliki karakteristik dan perilaku perhitungan biaya sewa masing-masing. Saya juga melengkapi metode `dari_baris_csv` pada `PompaAir` dan `Perontok` mengikuti pola yang digunakan pada `Traktor`.

Saya mempelajari pentingnya menjaga konsistensi data dan perilaku objek ketika menggunakan pewarisan.

## 3. Pengerjaan Tugas 2: Hierarki Pegawai

Pada Tugas 2, saya membuat kelas induk `Pegawai` dengan tiga kelas turunan:

- `PegawaiLapangan`, yang menambahkan tunjangan transport berdasarkan jumlah hari kerja.
- `PegawaiPenyuluh`, yang menghitung penghasilan berdasarkan gaji harian dan insentif kelompok binaan.
- `PegawaiStruktural`, yang membatasi jumlah hari pembayaran sebelum meneruskan perhitungan ke kelas induk.

Ketiga kelas tersebut menggunakan pola penimpaan metode yang berbeda.

Saya juga menerapkan `__str__`, `__repr__`, `__eq__`, dan `__hash__` pada kelas induk. Identitas objek pegawai ditentukan berdasarkan NIP.

## 4. Pengujian dan Perbaikan

Saya menjalankan pengujian menggunakan pytest, mypy, Ruff, dan pemeriksa disiplin PBO profil P06.

Pengujian membantu memastikan bahwa perhitungan penghasilan berjalan sesuai rancangan, nilai yang tidak valid ditolak, dan objek pegawai dapat digunakan sebagai kunci dictionary.

Saya juga melakukan perbaikan terhadap masalah format kode yang ditemukan oleh Ruff hingga seluruh pemeriksaan berhasil.

## 5. Kesimpulan

Praktikum P06 membantu saya memahami bahwa pewarisan bukan hanya tentang membuat kelas turunan, tetapi juga tentang merancang hubungan antarkelas dan menentukan perilaku yang sesuai untuk setiap jenis objek.

Saya perlu terus berlatih agar semakin memahami penggunaan `super()`, penimpaan metode, kesetaraan objek, dan pengujian otomatis.
