# LabLoan
Prototipe demonstrasi Tugas 10/11. Data JSON/dict di memori, satu proses saja, tanpa database. Data kembali ke awal saat restart. Akun uji petugas@labloan.test dan nadia@example.com, kata sandi demo123. Tidak untuk produksi.

Jalankan: `cd backend`, `python -m pip install -r requirements.txt`, `python app.py`, buka http://localhost:8000. Alternatif tanpa Flask: `python demo_server.py` (adapter HTTP lokal dengan core yang sama).

API: POST /api/auth/login, POST /api/auth/logout, GET /api/health, GET/POST /api/{alat,peminjam,peminjaman}, GET/PATCH/DELETE /api/{entitas}/{id}, GET /api/laporan. Bearer token demo. CRUD menggunakan lock satu proses. Source code demonstrasi dipublikasikan di repository ini; belum dideploy ke AWS. Multi-instance hanya untuk demo statis/health check.

Uji API: jalankan server bersih, lalu `python backend/test_api.py` dari folder proyek. Hasil pengujian adapter lokal terdapat dalam API_TEST_LOCAL.txt. `monitor.sh` dapat dijalankan dengan bash pada Linux.

## Coba LabLoan melalui GitHub

### GitHub Pages (demo browser)
Aktifkan Settings > Pages > Deploy from a branch > main > /docs > Save. URL yang diharapkan: https://hanif-12-01.github.io/komputasi-awan-dan-distribusi/ . Folder docs merupakan simulasi interaktif di browser (bukan server Flask/HTTP asli). Semua data fiktif, berubah hanya di RAM browser dan reset saat refresh. Jangan memasukkan data pribadi.

### GitHub Codespaces (frontend + backend Flask asli)
Di repository, pilih Code > Codespaces > Create codespace on main. Konfigurasi devcontainer memasang Flask. Jalankan `python backend/app.py` di terminal, lalu buka port 8000 dari tab Ports. Gunakan akun demo di atas. Untuk menguji API, buka terminal lain dan jalankan `python backend/test_api.py` pada server yang baru dimulai. Pertahankan port privat. Hentikan codespace setelah selesai untuk menghemat kuota. Konfigurasi Codespaces belum diuji di layanan tersebut.
