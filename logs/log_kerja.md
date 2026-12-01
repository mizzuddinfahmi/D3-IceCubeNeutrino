# 📝 Log Kerja Kelompok — Proyek Neutrino IceCube (Jalur D1)
### Berdasarkan Standar Panduan Resmi Departemen Fisika UNAIR (Bab 3.2 & Lampiran C)
**Kelompok:** D3 | **Sub-Jalur Resmi:** D1 (Katalog Alert ICECAT-1 & Cross-Match Sumber Astrofisika)  
**Anggota Tim:**
1. Muhammad Izzuddin Fahmi (182221011) — Koordinator Tim & Integrator
2. Muhammad Azzam Rahmadani (182221041) — Analis Data Primer ICECAT-1 & Astrometri
3. Mochammad Adriansyah Al Rizki (182231047) — Analis Statistik & Simulasi Scrambling
4. Muhammad Salman Salim Barabud (182231057) — Analis Fisika & Astrofisika Gamma
5. Wanda Aisyah (182231021) — Penjamin Mutu (Quality Assurance / QA)

---

## 📌 Ketentuan Aturan Kerja (Sesuai Panduan Bab 3.2)
1. **Frekuensi Pertemuan:** Kelompok bertemu **minimal 2 kali per minggu** di luar jam kuliah, masing-masing **minimal 60 menit**.
2. **Pencatatan Keputusan:** Setiap keputusan analisis (katalog pembanding, kriteria seleksi, ambang sudut $r_{90}$, jumlah iterasi) dicatat beserta alasannya sebelum melihat data (*pra-registrasi*).
3. **Eskalasi Masalah:** Kendala teknis yang macet lebih dari 2 hari wajib dilaporkan ke klinik analisis atau dosen pengampu.

---

## 📅 TABEL LOG KERJA RESMI (FORMAT LAMPIRAN C PANDUAN)
*(Satu baris per sesi kerja kelompok, minimal 2 sesi per minggu. Catatan kejujuran: baris dengan label `[RENCANA]` di bawah ini adalah templat jadwal yang harus diisi/disesuaikan oleh koordinator dengan tanggal, durasi, dan kehadiran rapat tim yang benar-benar terjadi.)*

| Tanggal | Sesi / Durasi | Anggota Hadir | Apa yang Dikerjakan (Aktivitas Konkret) | Keputusan Analisis atau Masalah Teknis |
|:---:|:---:|:---|:---|:---|
| **19 Nov 2026** | **Minggu 1 (Sesi 1)**<br>75 menit | *(Isi hadir riil)* | • Kick-off proyek, bedah Panduan Bab 3 & Bab 9.5 D1.<br>• Pembagian 5 peran resmi tim.<br>• Inisialisasi repo Git & SSH. | **Keputusan:** Menetapkan fokus tugas pada Jalur D1 sesuai arahan dosen; membentuk struktur direktori bersih (`doc/`, `notebooks/`, `src/`, `logs/`, `data/`). |
| **21 Nov 2026** | **Minggu 1 (Sesi 2)**<br>90 menit | *(Isi hadir riil)* | • Pengesahan dokumen pra-registrasi D1.<br>• Eksekusi unit test `notebooks/00_test_environment.ipynb`.<br>• Verifikasi hash SHA-256 data ICECAT-1. | **Keputusan:** Mengunci katalog pembanding pada Fermi-LAT 4FGL-DR4; parameter analisis dibekukan di `logs/rencana_analisis.md`. Lingkungan Python 3.12 lolos G0 & G1. |
| **25 Nov 2026** | **Minggu 2 (Sesi 1)**<br>60 menit | *(Isi hadir riil)* | • Audit 348 alert ICECAT-1 di `notebooks/01_akuisisi_audit_data.ipynb`.<br>• Ekstraksi parameter $r_{90}$, energi, signalness.<br>• Ekspor `data/processed/icecat_clean.parquet`. | **Keputusan:** Mengonfirmasi tidak ada nilai hilang (*NaN*); membedakan kategori `tier` (`gold`/`bronze`) dengan ambang `SIGNAL >= 0,5`. |
| **28 Nov 2026** | **Minggu 2 (Sesi 2)**<br>75 menit | *(Isi hadir riil)* | • Eksekusi `notebooks/02_transformasi_visualisasi.ipynb` (4 plot wajib D1).<br>• Kurasi katalog blazar Fermi 4FGL via HEASARC di NB 03.<br>• Uji *null test* algoritma cross-match di NB 04. | **Keputusan:** Menyaring kelas blazar `bll`, `fsrq`, `bcu` pada epok ICRS J2000; menerapkan aturan *unique matched alert* untuk mencegah pembobotan ganda. Gerbang G2 LULUS. |
| **30 Nov 2026** | **Minggu 3 (Sesi 1)**<br>90 menit | *(Isi hadir riil)* | • Eksekusi simulasi Monte Carlo RA Scrambling ($M = 10.000$) di NB 05.<br>• Konstruksi kurva distribusi null & kalkulasi $p$-value.<br>• Analisis lanjutan berbobot signalness & validasi ApJS 2023 di NB 06. | **Keputusan:** Mengonservasi deklinasi $\delta$ dan ukuran $r_{90}$ saat pengacakan Asensio Rekta; mencatat penalti *trial factor* Šidák ($K=18$) untuk variasi *flux cuts*. |
| **[RENCANA]**<br>*(Isi tgl riil)* | **Minggu 3 (Sesi 2)**<br>*(Isi durasi)* | *(Isi hadir riil)* | • Penyusunan & audit naskah laporan (`doc/report/`).<br>• Perumusan jawaban Pertanyaan Wajib Bab 9.1 & 9.5 di NB 07.<br>• Uji *cross-machine* di laptop anggota lain & audit ketertelusuran angka. | **Keputusan:** Menegakkan **Code Freeze** setelah uji lintas mesin; paket replikasi disiapkan di `doc/PAKET_REPLIKASI_D1.md`. |
| **[RENCANA]**<br>*(Isi tgl riil)* | **Minggu 4 (Sesi 1)**<br>*(Isi durasi)* | *(Isi hadir riil)* | • Pertukaran repositori dengan **Kelompok D1** untuk replikasi silang independen.<br>• Eksekusi kode kelompok mitra di laptop lokal.<br>• Pengisian Formulir Laporan Replikasi resmi (Lampiran E). | **Keputusan:** Mencatat hasil perbandingan reproduksibilitas $N_{\text{cocok}}$ dan $p$-value mitra; menindaklanjuti masukan teknis replikator. |
| **[RENCANA]**<br>*(Isi tgl riil)* | **Minggu 4 (Sesi 2)**<br>*(Isi durasi)* | *(Isi hadir riil)* | • Finalisasi laporan akhir PDF (6–8 halaman isi).<br>• Finalisasi Poster Ilmiah A1 Potret untuk mini-simposium.<br>• Gladi bersih tanya-jawab ujian lisan 15 menit per orang. | **Keputusan:** Mengesahkan laporan akhir memenuhi daftar periksa Lampiran G; seluruh berkas siap dikumpulkan (Gerbang G4). |

---

## 👥 RINCIAN AKUMULASI KONTRIBUSI INDIVIDU PER PEKAN

### 📅 Minggu 1: Fondasi Data, Audit, dan Pra-Registrasi (Gerbang G0 & G1)
* **Muhammad Izzuddin Fahmi (Koordinator):**
  - Menginisialisasi repositori Git dan remote SSH `git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git`.
  - Merestrukturisasi pemisahan folder dokumen (`doc/`), kode (`notebooks/`), modul (`src/`), dan log (`logs/`).
  - Mengesahkan dan membekukan dokumen pra-registrasi di [`logs/rencana_analisis.md`](rencana_analisis.md).
  - Menyusun kerangka induk naskah laporan akademik modular [`doc/report/laporan.tex`](../doc/report/laporan.tex).
* **Muhammad Azzam Rahmadani (Analis Data):**
  - Melakukan akuisisi berkas mentah `IceCube_Gold_Bronze_Tracks.csv` dan mencatat hash SHA-256 pada [`logs/checksum_data_mentah.txt`](checksum_data_mentah.txt).
  - Memverifikasi 348 entri alert: ketiadaan nilai hilang (*NaN*), rentang fisis $\alpha \in [0^\circ, 360^\circ)$, $\delta \in [-90^\circ, +90^\circ]$, dan $r_{90} > 0^\circ$.
  - Mengonstruksi struktur data teroptimasi `data/processed/icecat_clean.parquet`.
* **Mochammad Adriansyah Al Rizki (Analis Statistik):**
  - Mengembangkan fungsi vektorisasi kalkulasi pemisahan sudut bola `angular_distance_deg` pada [`src/utils.py`](../src/utils.py).
  - Menjalankan unit test astrometri bola pada [`notebooks/00_test_environment.ipynb`](../notebooks/00_test_environment.ipynb): pembuktian pemisahan ekuator-kutub = $90{,}0^\circ$ dan jarak titik identik = $0{,}0^\circ$.
* **Muhammad Salman Salim Barabud (Analis Fisika):**
  - Membaca primer fisika partikel (Bab 5 Panduan) dan README rilis ICECAT-1; menyiapkan perhitungan manual awal jarak sudut pemisahan.
  - Menyiapkan spesifikasi kolom astrometri katalog sinar-gamma Fermi 4FGL-DR4 via VizieR.
* **Wanda Aisyah (Penjamin Mutu / QA):**
  - Memverifikasi keseragaman dependensi pustaka Python 3.12 (`numpy`, `scipy`, `pandas`, `astropy`, `matplotlib`, `pyarrow`) di seluruh laptop anggota tim.
  - Memeriksa kelengkapan pengisian formulir evaluasi Gerbang G0 dan G1 pada [`logs/data_quality_log.md`](data_quality_log.md).

---

### 📅 Minggu 2: Kurasi Katalog, Cross-Match, & Pipeline End-to-End (Gerbang G2)
* **Muhammad Azzam Rahmadani (Analis Data):**
  - Mengeksekusi penuh [`notebooks/02_transformasi_visualisasi.ipynb`](../notebooks/02_transformasi_visualisasi.ipynb).
  - Mengonversi koordinat ekuatorial ke galaktik $(l, b)$ dan memproduksi 4 grafik distribusi wajib:
    1. `results/figures/fig01_distribusi_energi.pdf` (spektrum logaritma energi).
    2. `results/figures/fig02_distribusi_signalness.pdf` (bimodalitas Gold vs Bronze).
    3. `results/figures/fig03_luas_daerah_kesalahan.pdf` (luas kontur sudut $\Omega \approx \pi r_{90}^2$).
    4. `results/figures/fig04_distribusi_lintang_galaktik.pdf` (sebaran sinus lintang galaktik seragam).
    5. `results/figures/fig00_peta_langit_mollweide.pdf` (proyeksi bola langit seluruh alert).
  - Menulis draf **Bab 2 (Data dan Prosedur Audit)** pada [`doc/report/sections/02_data.tex`](../doc/report/sections/02_data.tex).
* **Muhammad Salman Salim Barabud (Analis Fisika):**
  - Mengeksekusi [`notebooks/03_estimasi_latar.ipynb`](../notebooks/03_estimasi_latar.ipynb): mengunduh katalog Fermi-LAT 4FGL-DR4 via `astroquery.vizier`.
  - Memfilter kelas blazar aktif (`bll`, `fsrq`, `bcu`), menyelaraskan epok ke ICRS/J2000, dan menyimpan ke `data/processed/fermi_4fgl_curated.parquet`.
  - Memverifikasi ketiadaan pergeseran koordinat (*astrometric offset*) antara katalog IceCube dan Fermi.
* **Mochammad Adriansyah Al Rizki (Analis Statistik):**
  - Mengeksekusi [`notebooks/04_inferensi_statistik.ipynb`](../notebooks/04_inferensi_statistik.ipynb): menerapkan kondisi pencocokan $\psi_{ij} \le r_{90, i}$ dan kebijakan *unique matched alert*.
  - Menghitung nilai kecocokan teramati awal $N_{\text{cocok}}^{\text{obs}}$ dan mengekspor ke `data/processed/matches_observed.json`.
  - Melakukan uji null test pada data sintetik seragam untuk memastikan algoritma tidak menghasilkan bias deteksi palsu di daerah kutub/tepi.
  - Menulis draf **Bab 3 (Metode Analisis)** pada [`doc/report/sections/03_metode.tex`](../doc/report/sections/03_metode.tex).
* **Wanda Aisyah (Penjamin Mutu / QA):**
  - Menjalankan *notebook* 01 dan 02 secara independen pada laptop terpisah untuk memastikan replikasi bebas galat (*cross-machine test*).
  - Memverifikasi bahwa *seed* acak generator (`random_state=42`) tercatat dan menghasilkan luaran identik.
  - Memeriksa pemenuhan persyaratan Gerbang G2.
* **Muhammad Izzuddin Fahmi (Koordinator):**
  - Mengawal eksekusi pipeline berurutan dari data mentah sampai keluaran pertama $N_{\text{cocok}}^{\text{obs}}$ (Tonggak M2).
  - Menulis draf **Bab 1 (Pendahuluan)** pada [`doc/report/sections/01_pendahuluan.tex`](../doc/report/sections/01_pendahuluan.tex).
  - Memeriksa sinkronisasi cabang kerja Git tim via Pull Request.

---

### 📅 Minggu 3: Simulasi Monte Carlo Penuh, Validasi, & Pembekuan Kode (Gerbang G3)
* **Mochammad Adriansyah Al Rizki (Analis Statistik):**
  - Mengeksekusi penuh [`notebooks/05_ketidakpastian.ipynb`](../notebooks/05_ketidakpastian.ipynb): simulasi Monte Carlo pengacakan RA ($\alpha \sim \text{Uniform}[0^\circ, 360^\circ)$) sebanyak $M = 1.000$ iterasi independen dengan mengonservasi deklinasi ($\delta$) dan ukuran $r_{90}$.
  - Membangun distribusi frekuensi null $N_{\text{cocok}}^{\text{null}}$, menghitung rata-rata ekspektasi acak murni $\langle N_{\text{cocok}}^{\text{null}} \rangle$, deviasi standar $\sigma_{\text{null}}$, serta nilai $p$-value empiris.
  - Memproduksi grafik histogram `results/figures/fig05_histogram_scrambling.pdf` dan mengekspor hasil ke `results/tables/hasil_d1_crossmatch.json`.
  - Menulis draf **Bab 4 (Hasil dan Pembahasan Numerik)** pada [`doc/report/sections/04_hasil.tex`](../doc/report/sections/04_hasil.tex).
* **Muhammad Salman Salim Barabud (Analis Fisika):**
  - Mengeksekusi [`notebooks/07_interpretasi_fisika.ipynb`](../notebooks/07_interpretasi_fisika.ipynb): memformulasikan sintesis mekanisme fotohadronik ($p\gamma$), rantai peluruhan pion, dan batas detektor terbinning.
  - Merumuskan jawaban resmi atas Pertanyaan Wajib Bab 9.1 dan 3 Pertanyaan Wajib Sub-Jalur D1.
  - Menulis draf **Bab 6 (Diskusi)** dan **Bab 7 (Kesimpulan)** pada [`sections/06_diskusi.tex`](../doc/report/sections/06_diskusi.tex) dan [`sections/07_kesimpulan.tex`](../doc/report/sections/07_kesimpulan.tex).
* **Wanda Aisyah (Penjamin Mutu / QA):**
  - Mengeksekusi [`notebooks/06_validasi.ipynb`](../notebooks/06_validasi.ipynb): menguji analisis lanjutan pembobotan *signalness* ($S_{\text{weighted}} = \sum C_i \times \text{Signalness}_i$) dan variasi pemotongan kuartil fluks sinar-gamma (*flux cuts*).
  - Menghitung penalti faktor uji coba (*trial factor*) secara transparan.
  - Menyusun tabel validasi kuantitatif 6 kolom format LaTeX (`results/tables/tabel_validasi.tex`) membandingkan audit kelompok terhadap data publikasi resmi ICECAT-1 (Abbasi et al., ApJS 2023).
  - Melakukan **Traceability Audit**: memverifikasi kecocokan seluruh angka di draf laporan terhadap keluaran sel *notebook*.
  - Menulis draf **Bab 5 (Validasi dan Penjaminan Mutu)** pada [`doc/report/sections/05_validasi.tex`](../doc/report/sections/05_validasi.tex).
* **Muhammad Azzam Rahmadani (Analis Data):**
  - Melakukan pengujian *Restart & Run All* pada seluruh 7 notebook di lingkungan terisolasi untuk memastikan kelayakan reproduksi (*zero manual intervention*).
  - Melakukan audit kesesuaian angka naskah laporan terhadap file JSON di `results/tables/`.
* **Muhammad Izzuddin Fahmi (Koordinator):**
  - Menegakkan **Code Freeze v1.0** dan menyiapkan paket replikasi untuk diserahkan ke kelompok mitra.

---

### 📅 Minggu 4: Replikasi Silang Kelompok D1, Laporan Akhir, & Simposium (Gerbang G4)
* **Muhammad Izzuddin Fahmi (Koordinator):**
  - Melakukan serah-terima repositori resmi dengan Koordinator **Kelompok D1** (jalur replikasi independen).
  - Mengisi dan menandatangani Formulir Laporan Replikasi resmi (Lampiran E Panduan).
  - Mengompilasi naskah akhir `doc/report/laporan.tex` menjadi `doc/report/laporan.pdf` (ketat 6–8 halaman isi sesuai ketentuan Bab 10 Panduan).
* **Wanda Aisyah (Penjamin Mutu / QA):**
  - Memimpin audit replikasi atas repositori milik Kelompok D1: memeriksa kelengkapan instruksi dependensi, eksekusi kode, dan keterulangan nilai kunci.
  - Memeriksa kepatuhan akhir draf laporan terhadap checklist Lampiran G Panduan.
* **Mochammad Adriansyah Al Rizki & Muhammad Azzam Rahmadani:**
  - Menjalankan replikasi independen atas repositori Kelompok D1 pada laptop lokal: menguji apakah hasil $N_{\text{cocok}}$ dan $p$-value kelompok mitra dapat direproduksi secara identik.
  - Mencatat evaluasi replikasi dan mendokumentasikan temuan teknis pada lembar penilaian replikasi.
* **Muhammad Salman Salim Barabud (Analis Fisika):**
  - Merancang tata letak dan memvisualisasikan data pada Poster Ilmiah ukuran **A1 Potret** untuk sesi mini-simposium kelas.
  - Memimpin gladi bersih simulasi ujian lisan (tanya jawab 15 menit per orang dengan komite penilai).
* **Seluruh Anggota Tim (Akumulasi Final):**
  - Mengumpulkan paket lengkap proyek (repositori GitHub, berkas laporan PDF, notebook terverifikasi, log kerja akumulasi, dan poster) paling lambat H+1 setelah simposium.

---

## 📋 TEMPLAT PENILAIAN SEJAWAT (PEER REVIEW - LAMPIRAN C PANDUAN)
*(Diisi oleh setiap anggota untuk menilai 4 rekan lainnya pada akhir Minggu 4)*

| No | Rekan yang Dinilai | Aspek Penilaian (Skala 1–5) | Nilai | Catatan Singkat & Alasan |
|:--:|:---|:---|:---:|:---|
| 1 | [Nama Rekan] | **Kontribusi:** Kontribusi pada analisis kode atau penulisan naskah | [1–5] | Keaktifan dalam menyelesaikan deliverables peran. |
| | | **Keandalan:** Tepat waktu menghadiri rapat dan menepati janji tugas | [1–5] | Kedisiplinan terhadap tenggat waktu mingguan. |
| | | **Kerja Sama:** Kemudahan komunikasi dan responsif dalam diskusi tim | [1–5] | Keterbukaan dalam memecahkan masalah bersama. |
| | | **Kualitas:** Ketelitian, kebenaran fisis, dan kebersihan pekerjaan | [1–5] | Kualitas kode dan ketepatan argumen ilmiah. |
