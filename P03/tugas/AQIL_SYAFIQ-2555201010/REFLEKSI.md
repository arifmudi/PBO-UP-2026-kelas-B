# Refleksi Praktikum P03

**Nama:** M. AQIL SYAFIQ
**NIM:** 2555201010
**Mata Kuliah:** Pemrograman Berorientasi Objek
**Praktikum:** P03 — Enkapsulasi dan Value Object

## 1. Hal yang Dipelajari

Pada praktikum P03, saya mempelajari konsep enkapsulasi dalam pemrograman berorientasi objek. Saya memahami bahwa atribut pada sebuah kelas perlu dilindungi agar tidak dapat diubah secara sembarangan.

Saya juga mempelajari penggunaan `@property` untuk menyediakan akses baca terhadap atribut dan setter untuk mengatur perubahan nilai dengan validasi.

Selain itu, saya mempelajari `dataclass(frozen=True)` untuk membuat value object yang nilainya tidak dapat diubah setelah objek dibuat.

## 2. Kesulitan yang Dihadapi

Kesulitan yang saya hadapi adalah memahami perbedaan antara atribut yang hanya dapat dibaca dan atribut yang dapat diubah melalui setter. Saya juga perlu memastikan bahwa validasi berjalan dengan benar ketika program menerima nilai yang tidak sesuai.

Dalam proses pengujian, saya belajar bahwa pengujian tidak hanya perlu memastikan data yang benar dapat diterima, tetapi juga memastikan data yang tidak valid ditolak.

## 3. Cara Mengatasi Kesulitan

Saya mengatasi kesulitan dengan mempelajari kembali panduan praktikum, memeriksa implementasi setiap kelas, dan menjalankan pengujian menggunakan `pytest`.

Saya juga menggunakan bantuan AI untuk memahami konsep dan mengevaluasi kesalahan, kemudian memeriksa kembali kode agar sesuai dengan ketentuan praktikum.

## 4. Hasil yang Diperoleh

Melalui praktikum ini, saya berhasil menerapkan enkapsulasi pada kelas `AlatTani`, `Penyewa`, dan `Petugas`. Saya juga membuat kelas `Alamat` sebagai value object yang bersifat immutable.

Saya memperoleh pemahaman yang lebih baik tentang penggunaan properti, validasi data, dan pengujian terhadap kondisi yang valid maupun tidak valid.

## 5. Kesimpulan

Praktikum P03 memberikan pemahaman bahwa enkapsulasi sangat penting untuk menjaga konsistensi dan keamanan data dalam sebuah objek. Saya menjadi lebih memahami cara mengatur akses atribut dan memastikan perubahan nilai dilakukan melalui validasi yang sesuai.

Materi ini menjadi dasar penting untuk mengembangkan program berorientasi objek yang lebih terstruktur dan mudah dipelihara.
