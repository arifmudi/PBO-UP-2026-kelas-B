# Refleksi Praktikum P02

## 1. Hal yang Saya Pelajari

Pada praktikum P02, saya mempelajari cara membuat kelas dan objek menggunakan Python. Saya memahami bahwa kelas dapat digunakan untuk merepresentasikan objek dalam suatu permasalahan, seperti penyewa, alat pertanian, dan petugas UPJA.

Saya juga belajar menggunakan constructor `__init__`, atribut privat, serta metode untuk menyediakan perilaku objek.

## 2. Pentingnya Metode pada Objek

Saya memahami bahwa objek sebaiknya menyediakan perilaku melalui metode, bukan sekadar membuka seluruh atributnya untuk diakses dari luar. Dengan cara ini, pengguna objek cukup memanggil metode yang tersedia tanpa harus mengetahui detail penyimpanan datanya.

## 3. Pelajaran tentang self

Kesalahan ketika lupa menuliskan parameter `self` menunjukkan bahwa metode instance membutuhkan referensi ke objek yang sedang digunakan. Tanpa `self`, pemanggilan metode dapat menghasilkan TypeError.

## 4. Pelajaran tentang Atribut

Ketika atribut tarif diubah langsung dari luar kelas, nilai tarif dapat menjadi negatif dan menghasilkan biaya sewa yang tidak wajar. Hal ini menunjukkan pentingnya menjaga atribut dan aturan data agar objek tidak berada dalam keadaan yang tidak valid.

## 5. Hasil Pengujian

Saya berhasil membuat tiga kelas, yaitu `Penyewa`, `AlatTani`, dan `Petugas`. Pengujian menggunakan pytest berhasil dengan hasil 11 passed. Pemeriksa PBO profil P02, mypy, dan Ruff juga berhasil dijalankan tanpa masalah.

## 6. Kesimpulan

Praktikum ini membantu saya memahami dasar pemrograman berorientasi objek, khususnya kelas, objek, constructor, atribut privat, metode, dan pengujian. Saya menyadari bahwa kode yang baik tidak hanya harus berjalan, tetapi juga perlu memiliki struktur yang jelas dan menjaga data objek.

## 7. Pertanyaan untuk Praktikum Berikutnya

Bagaimana cara menerapkan enkapsulasi agar perubahan atribut objek dapat dikendalikan dan aturan data tetap terjaga?
