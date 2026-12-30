# Refleksi P09

Pada praktikum ini saya mempelajari penggunaan kelas abstrak untuk menetapkan kewajiban yang harus dipenuhi kelas turunan. Saya juga memahami bahwa Protocol memungkinkan objek dari kelas yang berbeda digunakan melalui kontrak perilaku yang sama tanpa harus memiliki hubungan pewarisan.

Saya menerapkan ABC pada AlatTani dan Protocol pada Sewaan. GerobakDorong dapat memenuhi kontrak Sewaan tanpa mewarisi AlatTani. Saya juga menggunakan Enum untuk membatasi status transaksi agar tidak bergantung pada string bebas.

Pengujian membantu memastikan bahwa perubahan struktur kode tidak mengubah aturan biaya sewa. Saya juga memahami pentingnya snapshot transaksi agar perubahan tarif setelah transaksi dibuat tidak mengubah nota lama.

Hal yang masih ingin saya pelajari lebih lanjut adalah perbedaan pemeriksaan Protocol oleh mypy dan pemeriksaan saat program berjalan, khususnya ketika suatu kelas memenuhi kontrak secara kebetulan tetapi makna perilakunya berbeda.
