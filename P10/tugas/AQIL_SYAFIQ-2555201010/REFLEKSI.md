# REFLEKSI

## Refleksi Praktikum P10 — Eksepsi dan Penanganan Kegagalan

Pada praktikum P10, saya mempelajari cara menangani kesalahan program menggunakan hierarki eksepsi. Saya memahami bahwa tidak semua kesalahan harus ditangani dengan `ValueError`. Kesalahan data dapat dikelompokkan dalam cabang yang mewarisi `ValueError`, sedangkan pelanggaran aturan usaha dapat menggunakan cabang eksepsi tersendiri.

Saya menerapkan hierarki eksepsi pada proyek SIPALA, seperti kesalahan tarif, NIK, hari sewa, dan nomor telepon. Saya juga mempelajari bahwa penggunaan `raise ... from` membantu mempertahankan penyebab asli suatu kesalahan sehingga proses penelusuran masalah menjadi lebih mudah.

Selain itu, saya menerapkan context manager pada transaksi untuk mengembalikan keadaan data apabila terjadi kegagalan. Dengan demikian, perubahan yang belum berhasil tidak meninggalkan data dalam keadaan tidak konsisten.

Pada tugas penguatan kelas Kios, saya membuat hierarki galat untuk kesalahan data dan pelanggaran aturan usaha, menambahkan penerjemah pesan kesalahan, serta menulis pengujian untuk memastikan jenis eksepsi dan mekanisme rollback berjalan sesuai harapan.

Hal penting yang saya pelajari adalah urutan penanganan eksepsi harus dimulai dari kelas yang paling khusus, kemudian dilanjutkan ke kelas yang lebih umum. Saya juga memahami bahwa menelan eksepsi menggunakan `except Exception: pass` dapat menyembunyikan kegagalan dan membuat masalah sulit diketahui.

Kesulitan yang saya alami adalah menentukan pengelompokan eksepsi yang tepat dan memastikan perubahan kode tetap sesuai dengan aturan pemeriksaan PBO, mypy, dan Ruff. Saya mengatasinya dengan memeriksa pesan kesalahan, memperbaiki kode secara bertahap, dan menjalankan kembali pengujian.

Ke depannya, saya ingin lebih teliti dalam merancang hierarki eksepsi agar program lebih aman, mudah dipelihara, dan memberikan informasi kesalahan yang jelas kepada pengguna.

## Kesimpulan

Praktikum P10 membantu saya memahami bahwa penanganan kegagalan bukan sekadar menangkap kesalahan, tetapi juga mengelompokkan penyebabnya, menjaga konsistensi data, dan memberikan informasi yang tepat ketika program mengalami kegagalan.