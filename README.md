# LabLoan
Prototipe demonstrasi Tugas 10/11. Data JSON/dict di memori, satu proses saja, tanpa database. Data kembali ke awal saat restart. Akun uji petugas@labloan.test dan nadia@example.com, kata sandi demo123. Tidak untuk produksi.

Jalankan: `cd backend`, `python -m pip install -r requirements.txt`, `python app.py`, buka http://localhost:8000. Alternatif tanpa Flask: `python demo_server.py` (adapter HTTP lokal dengan core yang sama).

API: POST /api/auth/login, POST /api/auth/logout, GET /api/health, GET/POST /api/{alat,peminjam,peminjaman}, GET/PATCH/DELETE /api/{entitas}/{id}, GET /api/laporan. Bearer token demo. CRUD menggunakan lock satu proses. Source code demonstrasi dipublikasikan di repository ini; belum dideploy ke AWS. Multi-instance hanya untuk demo statis/health check.

Uji API: jalankan server bersih, lalu `python backend/test_api.py` dari folder proyek. Hasil pengujian adapter lokal terdapat dalam API_TEST_LOCAL.txt. `monitor.sh` dapat dijalankan dengan bash pada Linux.
