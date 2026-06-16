📄 README: Aplikasi Manajemen Gym & Antrian FIFO
Deskripsi Proyek
Aplikasi berbasis Command-Line Interface (CLI) yang dibangun menggunakan Python. Sistem ini berfungsi untuk mengelola data anggota gym (CRUD) dan mensimulasikan sistem antrian penggunaan fasilitas gym. Aplikasi ini menggunakan member_gym.csv sebagai database flat-file utama.

Alur Kerja & Implementasi Struktur Data

1. Inisialisasi & Setup Database (I/O)
Saat program pertama kali dijalankan (Mulai), sistem akan membaca file member_gym.csv. Data tersebut kemudian dimuat ke dalam memori (RAM) menggunakan struktur data Hash Map (Dictionary di Python).

Alasan pemilihan: Hash Map memungkinkan pencarian, penambahan, dan pembaruan data secara instan dengan menggunakan ID_Member sebagai Key.

2. Operasi CRUD (Menu 1 - 4)
Fitur Create, Read, Update, dan Delete dilakukan secara langsung di dalam Hash Map. Setiap kali ada perubahan data (seperti menambah member baru atau mengubah program latihan), fungsi simpan_ke_csv() akan dipanggil agar perubahan tersebut langsung ditulis ulang ke file .csv, sehingga data tidak hilang saat program ditutup.

3. Sistem Antrian (Menu 5 - 7)
Sistem menggunakan struktur data Queue (diimplementasikan menggunakan List) untuk mengatur antrian penggunaan alat berat atau sesi Personal Trainer.

Alasan pemilihan: Queue berjalan dengan prinsip FIFO (First In, First Out). Member yang masuk antrian lebih dulu (append()) akan dipanggil dan dikeluarkan dari antrian lebih dulu (pop(0)), merepresentasikan antrian di dunia nyata secara akurat.

4. Algoritma Sorting (Menu 8)
Menggunakan algoritma Bubble Sort untuk menampilkan daftar nama member secara alfabetis dari A sampai Z. Algoritma ini membandingkan huruf pertama dari setiap nama dan menukarnya (swap) jika posisinya belum berurutan.

5. Algoritma Searching (Menu 9)
Menggunakan Binary Search untuk mencari profil member secara spesifik berdasarkan input ID_Member. Karena syarat utama Binary Search adalah datanya harus terurut, sistem di latar belakang akan mengurutkan kumpulan ID tersebut terlebih dahulu sebelum melakukan pencarian dengan cara membagi dua area pencarian (Divide and Conquer), sehingga proses penemuan data jauh lebih cepat daripada mencari satu per satu dari awal.