# Praktikum_11

# Tugas Mandiri 11 — Refactoring dengan SOLID (SRP, OCP, DIP)
## Deskripsi Proyek

Proyek Tugas Mandiri 11 bertujuan untuk memahami dan menerapkan prinsip SOLID dalam pemrograman berorientasi objek melalui proses refactoring kode.

Studi kasus yang digunakan adalah validasi data mahasiswa, yang meliputi:

Validasi SKS

Validasi Prasyarat Mata Kuliah

Validasi Umur Mahasiswa

Proyek ini menampilkan perbandingan kode sebelum dan sesudah refactoring untuk menunjukkan dampak penerapan prinsip SOLID terhadap kualitas kode.

## Struktur Folder
TUGAS MANDIRI 11
│
├── after_refactor
│   ├── i_validator.py
│   ├── prasyarat_validator.py
│   ├── sks_validator.py
│   ├── umur_validator.py
│   ├── validation_service.py
│   ├── validator_factory.py
│   └── main.py
│
└── before_refactor
    └── validator_manager_ifelse.py
    Penjelasan Implementasi
🔹 Before Refactor

Folder before_refactor berisi file:

validator_manager_ifelse.py

Pada tahap ini, seluruh proses validasi (SKS, prasyarat, dan umur) ditangani oleh satu kelas besar menggunakan banyak kondisi if-else.

## Permasalahan:

Melanggar Single Responsibility Principle (SRP)
Satu kelas memiliki terlalu banyak tanggung jawab.

Melanggar Open/Closed Principle (OCP)
Penambahan validasi baru mengharuskan perubahan pada kode yang sudah ada.

Melanggar Dependency Inversion Principle (DIP)
Kode bergantung langsung pada implementasi konkret, bukan pada abstraksi.

🔹 After Refactor

Folder after_refactor berisi hasil refactoring dengan penerapan prinsip SOLID.

## Komponen Utama:

i_validator.py
Interface (abstraksi) validator sebagai kontrak dasar.

Validator Spesifik:

sks_validator.py

prasyarat_validator.py

umur_validator.py

Masing-masing kelas hanya menangani satu jenis validasi.

validator_factory.py
Bertugas membuat objek validator sesuai kebutuhan.

validation_service.py
Mengelola dan menjalankan proses validasi menggunakan validator.

main.py
Entry point untuk menjalankan program.

## Perbaikan yang Dicapai:

SRP → Setiap kelas memiliki satu tanggung jawab

OCP → Mudah menambahkan validator baru tanpa mengubah kode lama

DIP → Program bergantung pada interface, bukan implementasi konkret

## Contoh Output Program

Saat file main.py dijalankan, program akan menampilkan output seperti berikut:

=== Validasi SKS ===
Menjalankan validasi SKS...
Hasil: LULUS


=== Validasi Prasyarat ===
Menjalankan validasi Prasyarat...
Hasil: GAGAL


=== Validasi Umur ===
Menjalankan validasi umur...
Hasil: LULUS

## Kesimpulan

Dengan menerapkan prinsip SOLID, kode menjadi:

Lebih rapi dan terstruktur

Lebih mudah dipelihara dan dikembangkan

Lebih fleksibel terhadap perubahan

Tidak perlu mengubah kode utama saat menambahkan aturan validasi baru

Refactoring ini membuktikan bahwa desain kode yang baik sangat berpengaruh terhadap kualitas dan skalabilitas aplikasi.

