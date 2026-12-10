# Refleksi Praktikum P04

## Identitas
- **Nama:** M. Aqil Syafiq
- **NIM:** 2555201010
- **Mata Kuliah:** Pemrograman Berorientasi Objek
- **Praktikum:** P04 – Milik Kelas dan Milik Objek

## 1. Hal yang Saya Pelajari

Pada praktikum P04, saya mempelajari perbedaan antara anggota kelas dan anggota objek. Saya memahami bahwa konstanta kelas dapat digunakan untuk menyimpan nilai tetap yang dibutuhkan bersama oleh seluruh objek.

Saya juga mempelajari penggunaan `@staticmethod` untuk menjalankan fungsi yang tidak membutuhkan akses terhadap objek maupun kelas secara langsung, serta `@classmethod` untuk menjalankan operasi yang membutuhkan akses terhadap kelas.

## 2. Penerapan pada Program

Pada class `AlatTani`, saya menerapkan konstanta untuk menentukan batas tarif minimum, tarif maksimum, persentase denda, dan pemisah data. Saya juga menggunakan static method untuk memeriksa kewajaran tarif dan memformat nilai rupiah.

Class method digunakan untuk mengetahui jumlah alat yang berhasil didaftarkan dan membuat objek berdasarkan data berbentuk teks.

Pada class `Kios`, saya menerapkan konsep yang sama dalam pengelolaan produk UMKM. Program memiliki konstanta harga, persentase keuntungan, penghitung jumlah produk, serta method untuk membuat objek dari baris data.

## 3. Kesulitan yang Dihadapi

Kesulitan yang saya hadapi adalah memahami kapan sebaiknya menggunakan method biasa, static method, dan class method. Saya juga perlu memastikan penghitung objek bertambah dengan benar dan hanya berubah ketika objek berhasil dibuat.

Untuk mengatasi kesulitan tersebut, saya mempelajari kembali contoh pada materi praktikum, memperbaiki implementasi, dan menjalankan pengujian terhadap berbagai kondisi, termasuk data yang tidak valid.

## 4. Hasil dan Evaluasi

Setelah melakukan perbaikan dan pengujian, program berhasil melewati 95 pengujian. Pemeriksaan menggunakan mypy dan Ruff juga berhasil, serta pemeriksaan disiplin berorientasi objek untuk profil P04 dinyatakan lolos.

Dari hasil tersebut, saya memahami bahwa pengujian penting untuk memastikan program tidak hanya berjalan pada kondisi normal, tetapi juga mampu menangani masukan yang tidak sesuai aturan.

## 5. Kesimpulan

Praktikum P04 membantu saya memahami penggunaan konstanta kelas, static method, dan class method dalam pemrograman berorientasi objek. Saya juga belajar bahwa pemilihan jenis method harus disesuaikan dengan tanggung jawab dan kebutuhan suatu kelas.

Ke depannya, saya ingin lebih mandiri dalam merancang kelas, menulis pengujian, dan memperbaiki kesalahan program.
