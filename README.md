# Domino Django — Panduan Pengembangan UAS

> Proyek pengembangan ulang permainan Domino menggunakan Python dan Django. Repository CLI sebelumnya digunakan sebagai **referensi aturan dan perilaku permainan**, bukan sebagai kode yang harus disalin seluruhnya.

## 1. Repository

- **Repository baru:** https://github.com/Chilliope/domino-django
- **Repository referensi CLI:** https://github.com/Chilliope/domino-python
- **Branch utama:** `main`
- **Branch anggota:** `erlang`, `rama`, `luthfi`, `fadil`

Repository CLI berisi implementasi awal pada `main.py` dan `modul_domino.py`. Gunakan keduanya untuk memahami pembagian kartu, validasi langkah, pemasangan kartu, giliran CPU, kondisi permainan berakhir, dan perhitungan poin.

## 2. Tujuan proyek

Membangun ulang permainan Domino sebagai aplikasi web Django yang:

- Memiliki aturan permainan yang konsisten dengan versi CLI.
- Dapat dimainkan melalui browser.
- Memisahkan aturan permainan, alur request Django, dan tampilan.
- Memiliki validasi input dan penanganan kondisi permainan yang jelas.
- Dilengkapi pengujian agar lebih siap untuk demonstrasi UAS.

## 3. Aturan permainan acuan

Versi awal mengikuti mekanisme berikut:

1. Menggunakan satu set domino **double-six** yang terdiri dari 28 kartu.
2. Permainan terdiri dari empat pemain: satu pemain manusia dan tiga CPU.
3. Setiap pemain menerima tujuh kartu.
4. Tidak ada pengambilan kartu tambahan setelah pembagian awal.
5. Pemain hanya boleh memasang kartu yang cocok dengan salah satu ujung terbuka meja.
6. Jika kartu cocok pada kedua ujung, pemain dapat memilih sisi pemasangan.
7. Jika tidak memiliki langkah yang sah, pemain melewati giliran (*pass*).
8. Pemain yang menghabiskan seluruh kartu terlebih dahulu memenangkan permainan.
9. Jika terjadi kondisi buntu setelah empat giliran pass berturut-turut, permainan dihitung berdasarkan total nilai titik kartu yang tersisa. Nilai terendah menjadi pemenang; nilai sama menghasilkan seri.
10. Pada versi awal, CPU memilih salah satu langkah legal secara acak. Strategi CPU yang lebih kompleks hanya ditambahkan jika disepakati bersama.

**Catatan:** Aturan di atas adalah spesifikasi awal berdasarkan perilaku versi CLI. Jika ditemukan bug atau ketidakkonsistenan pada implementasi lama, jangan menyalin bug tersebut. Diskusikan dan catat perubahan aturan sebelum mengubah perilaku permainan.

## 4. Pembagian tugas tim

Setiap anggota bertanggung jawab atas branch masing-masing. Pembagian berikut menjadi batas kepemilikan awal agar pekerjaan tidak saling menimpa.

| Anggota | Fokus | Tanggung jawab utama |
|---|---|---|
| **Erlang** | Game engine dan integrasi | Mendesain kontrak data permainan, implementasi inti aturan, integrasi service, review, dan integrasi akhir |
| **Rama** | Django backend | Konfigurasi aplikasi Django, URL routing, views, alur request, session permainan, dan validasi request |
| **Luthfi** | Frontend dan UI | Django templates, layout papan domino, tampilan kartu pemain/CPU, CSS, JavaScript interaksi, dan responsif |
| **Fadil** | CPU dan quality assurance | Logika giliran CPU, pemilihan langkah legal, pengujian aturan dan alur permainan, reproduksi bug, serta dokumentasi cara menjalankan proyek |

### Rincian tugas

#### Erlang — Game engine dan integrasi

- Menentukan struktur data kartu, tangan pemain, meja, dan status permainan.
- Mengembangkan atau mengoordinasikan modul aturan inti:
  - pembuatan dan pengacakan dek;
  - pembagian kartu;
  - pemeriksaan kecocokan kartu;
  - pemasangan kartu di ujung kiri/kanan;
  - penghapusan kartu dari tangan;
  - perhitungan poin;
  - pemeriksaan kondisi menang, seri, dan buntu.
- Menetapkan antarmuka fungsi/service yang dipakai backend dan CPU.
- Mengintegrasikan perubahan dari branch anggota melalui Pull Request.
- Melakukan review perubahan sebelum masuk ke `main`.

#### Rama — Django backend

- Menyiapkan konfigurasi project dan aplikasi Django.
- Membuat URL routing dan views untuk halaman permainan.
- Menghubungkan aksi pemain dari browser ke game service.
- Mengelola state permainan menggunakan Django session untuk versi awal.
- Memastikan request hanya menerima aksi yang valid dan tidak mempercayai data kartu dari browser.
- Menangani kondisi sesi kosong, permainan selesai, refresh halaman, dan pesan error.
- Menjaga agar view tidak berisi seluruh aturan permainan; aturan tetap berada di service.

#### Luthfi — Frontend dan UI

- Membuat halaman awal dan halaman papan permainan.
- Menampilkan kartu pemain sebagai elemen yang dapat dipilih.
- Menampilkan susunan kartu di meja dan ujung yang dapat dipasangi kartu.
- Menampilkan jumlah kartu CPU tanpa membocorkan isi tangan CPU.
- Membuat kontrol pilih kartu, pilih sisi, pass jika diizinkan, dan mulai ulang.
- Menampilkan pesan validasi, giliran, status permainan, dan hasil akhir.
- Memastikan tampilan dapat digunakan pada ukuran layar desktop dan mobile.
- Menggunakan endpoint/form yang disepakati dengan Rama; jangan membuat aturan permainan sendiri di JavaScript.

#### Fadil — CPU dan quality assurance

- Mengimplementasikan perilaku CPU berdasarkan daftar langkah legal dari game engine.
- Memastikan CPU tidak memasang kartu yang tidak cocok.
- Mengimplementasikan pemilihan langkah acak untuk perilaku awal, sesuai versi CLI.
- Menguji kasus kartu cocok di kiri, kanan, kedua sisi, dan tidak cocok.
- Menguji kondisi pass beruntun, kartu habis, skor akhir, dan seri.
- Menulis atau mengoordinasikan automated tests untuk service dan alur Django.
- Mencatat langkah reproduksi untuk setiap bug dan membantu memperbarui panduan penggunaan.

## 5. Struktur kode yang dituju

Struktur final dapat disesuaikan ketika project dibuat, tetapi pemisahan tanggung jawab disarankan seperti berikut:

```text
domino-django/
├── manage.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── game/
│   ├── migrations/
│   ├── services/
│   │   ├── deck.py
│   │   ├── rules.py
│   │   ├── engine.py
│   │   └── cpu.py
│   ├── templates/
│   │   └── game/
│   ├── static/
│   │   └── game/
│   ├── tests/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

Struktur ini merupakan target awal, bukan instruksi untuk membuat semua file sekaligus. Implementasikan bertahap dan sepakati interface antar modul sebelum integrasi.

## 6. Kontrak kerja antaranggota

Agar pekerjaan bisa digabungkan tanpa konflik:

- **Game engine** menjadi sumber kebenaran untuk aturan dan validasi permainan.
- **Backend** memanggil game service dan mengelola session; backend tidak menggandakan aturan.
- **Frontend** mengirim pilihan pemain dan menampilkan data yang diberikan backend; frontend tidak menentukan apakah langkah kartu sah.
- **CPU** menggunakan fungsi pemeriksaan langkah legal dari game engine, bukan membuat pemeriksaan kecocokan versi sendiri.
- Jangan mengubah nama fungsi, format state, atau struktur data lintas modul tanpa memberi tahu anggota yang bergantung pada interface tersebut.
- Jika interface belum tersedia, sepakati bentuk input dan output terlebih dahulu melalui diskusi atau Pull Request kecil.

## 7. Git workflow

### Clone repository

```bash
git clone https://github.com/Chilliope/domino-django.git
cd domino-django
```

### Pindah ke branch masing-masing

Setiap anggota bekerja pada branch sendiri:

```bash
git switch erlang
# atau: git switch rama
# atau: git switch luthfi
# atau: git switch fadil
```

Jika repository sudah pernah di-clone, ambil perubahan terbaru sebelum mulai bekerja:

```bash
git fetch origin
git switch <branch-kalian>
git pull origin <branch-kalian>
```

### Simpan dan kirim pekerjaan

```bash
git add .
git commit -m "feat: describe your change"
git push -u origin <branch-kalian>
```

Ganti `<branch-kalian>` dengan branch masing-masing.

### Integrasi ke main

1. Push pekerjaan ke branch anggota.
2. Buat Pull Request dari branch anggota menuju `main`.
3. Jelaskan perubahan dan cara mengujinya.
4. Minta review minimal satu anggota lain.
5. Pastikan pengujian terkait lulus.
6. Merge hanya setelah konflik dan catatan review diselesaikan.

**Jangan push pekerjaan fitur langsung ke `main`.** Jangan melakukan force push atau mengubah history branch bersama tanpa koordinasi.

## 8. Standar kualitas dan pengujian

Sebelum Pull Request diajukan, pastikan:

- Aplikasi dapat dijalankan tanpa error.
- Tidak ada syntax error atau import yang gagal.
- Input kartu dan sisi pemasangan divalidasi di server.
- Kartu yang sudah dimainkan tidak muncul lagi di tangan.
- CPU hanya memainkan langkah legal.
- Isi tangan CPU tidak dikirim ke tampilan pemain.
- Kondisi menang, pass beruntun, buntu, seri, dan skor akhir diuji.
- Tidak ada secret, password, atau file `.env` yang ikut di-commit.
- Perubahan tidak merusak pekerjaan anggota lain.

Gunakan automated tests Django/Python. Jangan hanya mengandalkan pengujian manual melalui browser.

## 9. Referensi belajar

- [Repository Domino CLI](https://github.com/Chilliope/domino-python) — referensi implementasi awal.
- [Dokumentasi resmi Django](https://docs.djangoproject.com/en/6.0/) — tutorial, views, templates, forms, sessions, static files, dan testing.
- [Django Tutorial](https://docs.djangoproject.com/en/6.0/intro/tutorial01/) — panduan membangun aplikasi Django secara bertahap.

## 10. Catatan akhir

README ini menjadi panduan pembagian tugas dan aturan kolaborasi awal. Jika ada perubahan pembagian kerja, aturan domino, atau struktur aplikasi, diskusikan bersama dan perbarui dokumentasi agar seluruh anggota menggunakan acuan yang sama.

**Prioritas tim: aplikasi berjalan stabil, aturan permainan benar, kode mudah dipahami, dan setiap anggota mampu menjelaskan bagian yang dikerjakannya.**
