# Domino Django

Aplikasi permainan domino berbasis web yang dibangun menggunakan Python dan Django sebagai proyek UAS.

Repository ini saat ini berisi **fondasi startup Django**. Aturan permainan, CPU, antarmuka permainan, dan integrasi fitur akan dikembangkan secara bertahap pada tahap berikutnya.

## Teknologi

- Python
- Django 6.1.4
- SQLite untuk database pengembangan
- Django Template System (akan digunakan saat halaman fitur mulai dikembangkan)

## Persiapan

Pastikan Python sudah terpasang. Periksa instalasi:

```bash
py --version
```

Clone repository dan masuk ke direktori proyek:

```bash
git clone https://github.com/Chilliope/domino-django.git
cd domino-django
```

Buat dan aktifkan virtual environment.

**Windows PowerShell:**

```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
py -m venv venv
venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Pasang dependency:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Menjalankan aplikasi

Jalankan pemeriksaan konfigurasi Django:

```bash
python manage.py check
```

Buat tabel bawaan Django pada database lokal:

```bash
python manage.py migrate
```

Jalankan development server:

```bash
python manage.py runserver
```

Buka alamat berikut di browser:

- Halaman utama: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

Halaman utama menampilkan status bahwa server Django berjalan. Halaman tersebut adalah pemeriksaan startup, bukan halaman permainan.

Untuk menghentikan server, tekan `Ctrl+C` pada terminal.

## Membuat akun admin

Buat akun administrator lokal dengan perintah:

```bash
python manage.py createsuperuser
```

Ikuti instruksi terminal, kemudian masuk melalui http://127.0.0.1:8000/admin/.

## Cara kerja fondasi Django

Alur request dasar pada proyek ini:

1. Browser mengirim HTTP request ke server Django.
2. Django memproses request melalui middleware yang terdaftar di `config/settings.py`.
3. Django membaca `ROOT_URLCONF` untuk menemukan konfigurasi URL, yaitu `config/urls.py`.
4. URL yang cocok diarahkan ke view. Saat ini URL `/` diarahkan ke fungsi `home`, sedangkan `/admin/` diarahkan ke Django Admin.
5. View mengembalikan HTTP response yang dikirim Django kembali ke browser.

Gambaran alur:

```text
Browser
   |
   | HTTP request
   v
Django Middleware
   |
   v
config/urls.py
   |
   +---- /       -> home view -> HTTP response
   |
   +---- /admin/ -> Django Admin
```

### Peran file utama

| File/folder | Fungsi |
|---|---|
| `manage.py` | Menjalankan perintah administrasi Django seperti `runserver`, `migrate`, dan `test`. |
| `config/settings.py` | Menyimpan konfigurasi aplikasi, database, middleware, bahasa, zona waktu, dan aplikasi terpasang. |
| `config/urls.py` | Memetakan URL yang diminta browser ke view. |
| `config/asgi.py` | Entry point aplikasi untuk server ASGI. |
| `config/wsgi.py` | Entry point aplikasi untuk server WSGI. |
| `requirements.txt` | Daftar dependency Python yang diperlukan proyek. |
| `db.sqlite3` | Database lokal yang dibuat setelah migrasi; tidak disimpan ke Git. |
| `venv/` | Virtual environment lokal; tidak disimpan ke Git. |

## Konfigurasi lingkungan

Pengaturan pengembangan memiliki nilai default agar proyek dapat langsung dijalankan secara lokal. Variabel lingkungan berikut dapat digunakan untuk mengganti nilai tersebut:

| Variabel | Kegunaan |
|---|---|
| `DJANGO_SECRET_KEY` | Secret key Django. |
| `DJANGO_DEBUG` | Mengaktifkan atau menonaktifkan mode debug. |
| `DJANGO_ALLOWED_HOSTS` | Daftar hostname yang dipisahkan dengan koma. |

Jangan gunakan secret key pengembangan atau `DEBUG=True` pada deployment produksi. Jangan commit file yang berisi secret.

## Perintah pengembangan

```bash
# Memeriksa konfigurasi
python manage.py check

# Menjalankan server lokal
python manage.py runserver

# Membuat dan menerapkan migrasi database
python manage.py makemigrations
python manage.py migrate

# Menjalankan seluruh automated tests
python manage.py test
```

## Struktur repository saat ini

```text
domino-django/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

Struktur akan bertambah ketika aplikasi permainan dan modul-modulnya mulai diimplementasikan. Hindari membuat modul fitur sebelum tanggung jawab dan antarmuka antarbagian disepakati oleh tim.

## Kolaborasi Git

Branch kerja tim:

- `main`: fondasi stabil dan integrasi.
- `erlang`: game engine dan integrasi.
- `rama`: backend Django.
- `luthfi`: frontend dan tampilan.
- `fadil`: CPU dan quality assurance.

Ambil perubahan terbaru sebelum bekerja:

```bash
git fetch origin
git switch <branch-kalian>
git pull origin <branch-kalian>
```

Kirim pekerjaan ke branch masing-masing:

```bash
git add .
git commit -m "type: describe your change"
git push -u origin <branch-kalian>
```

Integrasikan fitur ke `main` melalui Pull Request agar perubahan dapat ditinjau dan diuji terlebih dahulu. Jangan mengirim pekerjaan fitur langsung ke `main`.

## Catatan keamanan

Konfigurasi ini ditujukan untuk pengembangan lokal dan pembelajaran. Sebelum deployment, tinjau kembali secret key, debug mode, allowed hosts, HTTPS, database, static files, dan pengaturan keamanan Django.
