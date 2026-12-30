# Keputusan Desain P09

## 1. AlatTani menggunakan ABC
AlatTani menggunakan kelas abstrak karena menjadi dasar bagi seluruh jenis alat tani. Kelas ini tidak seharusnya dibuat menjadi objek langsung. Method biaya_tambahan() dan syarat_pemakaian() dijadikan abstrak agar setiap kelas turunan wajib menyediakan implementasinya. ABC membantu mendeteksi kelalaian ketika objek kelas turunan dibuat.

## 2. Sewaan menggunakan Protocol
Sewaan menggunakan Protocol karena kontrak penyewaan dapat dipenuhi oleh kelas yang tidak memiliki hubungan pewarisan. Traktor, PompaAir, Perontok, dan GerobakDorong dapat digunakan melalui kontrak yang sama. GerobakDorong tidak perlu mewarisi AlatTani untuk dapat dimasukkan ke DaftarHarga.

## 3. StatusSewa menggunakan Enum
Status transaksi menggunakan Enum agar pilihan status dibatasi pada DIPESAN, BERJALAN, SELESAI, dan BATAL. Dengan demikian, kesalahan penulisan string status dapat dihindari dan aturan perubahan status lebih mudah divalidasi.

## 4. Snapshot transaksi
BarisSewa menyimpan tarif dan subtotal saat transaksi dibuat. Perubahan tarif alat setelah transaksi tidak mengubah nota lama. Hal ini menjaga konsistensi catatan transaksi.

## 5. Kesimpulan
ABC digunakan ketika terdapat hubungan pewarisan dan kewajiban method yang harus dipenuhi kelas turunan. Protocol digunakan ketika beberapa kelas berbeda perlu menyediakan kemampuan yang sama tanpa dipaksa berada dalam satu hierarki pewarisan. Keduanya dipilih berdasarkan kebutuhan desain.
