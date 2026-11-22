# 🌌 MASTERPLAN PROYEK FISIKA PARTIKEL ICECUBE (JALUR D)
### Analisis Alert Real-Time ICECAT-1 & Variabilitas Temporal Blazar TXS 0506+056
**Tema Hadiah Nobel Fisika 2026 — Francis Halzen & IceCube Neutrino Observatory**  
**Program Studi S-1 Fisika, Departemen Fisika, FST, Universitas Airlangga (2026)**  
**Dosen Pengampu:** Andi Hamim Zaidan, S.Si., M.Sc., Ph.D.  

---

## 👥 Roster Tim & Matriks Tanggung Jawab

| No | Nama Mahasiswa | NIM | Peran Utama | Tanggung Jawab Kunci |
|:---:|---|:---:|---|---|
| 1 | **Muhammad Izzuddin Fahmi** | 182221011 | **Koordinator Tim** | Manajemen git/repositori, koordinasi jadwal, integrasi naskah laporan LaTeX, mitigasi risiko replikasi. |
| 2 | **Muhammad Azzam Rahmadani** | 182221041 | **Analis Data** | Ekstraksi dataset, audit integritas (G0/G1), kurasi data, normalisasi laju livetime, pembuatan gambar/peta langit. |
| 3 | **Mochammad Adriansyah Al Rizki** | 182231047 | **Analis Statistik** | Formulasi likelihood & pemindaian Poisson, algoritma *in-season scrambling*, perhitungan $p$-value & signifikansi $\sigma$. |
| 4 | **Muhammad Salman Salim Barabud** | 182231057 | **Analis Fisika / QA** | Penjamin mutu (*code review*), penegakan *blind analysis*, validasi angka vs makalah *Science 2018* (G3), interpretasi fisis. |

---

## 🎯 MILESTONE INDIVIDUAL BERDASARKAN PERAN & TANGGUNG JAWAB

Agar setiap anggota tim memiliki target terukur yang jelas setiap minggunya, berikut adalah matriks milestone spesifik untuk masing-masing personil:

---

### 1. 👑 Muhammad Izzuddin Fahmi (Koordinator Tim)
*Fokus Utama: Arsitektur Repositori, Manajemen Jadwal, Integrasi Naskah LaTeX, & Pengendalian Replikasi.*

* **Milestone Minggu 1 (Infrastruktur & Koordinasi Awal)**:
  * [ ] Menyiapkan repositori Git, *branching strategy*, dan pendaftaran kernel `icecube-uas`.
  * [ ] Memastikan seluruh anggota tim berhasil menjalankan `setup.sh` tanpa galat dependensi.
  * [ ] Menyelenggarakan rapat perdana tim, menetapkan target pra-registrasi, dan mencatat presensi di `logs/log_kerja.md`.
  * [ ] Memverifikasi kelayakan struktur berkas `report/laporan.tex`.
* **Milestone Minggu 2 (Manajemen Integrasi Tahap 1)**:
  * [ ] Mengintegrasikan draf **Bab 1 (Pendahuluan)** dan **Bab 2 (Data)** ke dalam `report/laporan.tex`.
  * [ ] Memantau pemenuhan Gerbang G2 (uji ketahanan pipeline sintetis) dan memastikan kepatuhan jadwal.
  * [ ] Mendokumentasikan log kerja kelompok minggu ke-2 di `logs/log_kerja.md`.
* **Milestone Minggu 3 (Pembekuan Repositori & Integrasi Tahap 2)**:
  * [ ] Mengintegrasikan draf **Bab 3 (Metode)** dan **Bab 4 (Hasil)** ke dalam `report/laporan.tex`.
  * [ ] Memimpin sesi *Code Freeze* di akhir Minggu 3: memastikan seluruh notebook berjalan dari awal hingga akhir (*clean run*) dan memberi tag rilis `v1.0`.
  * [ ] Memverifikasi ketersediaan berkas kunci `results/tables/hasil_utama.json`.
* **Milestone Minggu 4 (Replikasi Silang, Finalisasi Laporan, & Simposium)**:
  * [ ] Menyerahkan paket replikasi resmi ke kelompok penilai dan menerima paket replikasi milik kelompok mitra (Gerbang G4).
  * [ ] Mengoordinasikan kompilasi final naskah laporan ke `report/laporan.pdf` (ketat 6–8 halaman isi + lampiran).
  * [ ] Mengoordinasikan desain dan pencetakan poster ilmiah A1 potret (594 × 841 mm).
  * [ ] Mengumpulkan berkas penilaian sejawat (*peer rating*) dan refleksi individu seluruh anggota.

---

### 2. 📊 Muhammad Azzam Rahmadani (Analis Data)
*Fokus Utama: Pemuatan Data Mentah, Audit Integritas (G0/G1), Normalisasi Livetime, & Visualisasi Astrometri.*

* **Milestone Minggu 1 (Audit Data & Visualisasi Bola Langit — G0 & G1)**:
  * [ ] Mengekstrak arsip `txs_0506` dan `icecat_1` ke direktori `data/raw/`.
  * [ ] Menghitung hash SHA-256 berkas mentah dan mencatat hasilnya di `logs/data_quality_log.md` (Gate G0).
  * [ ] Menjalankan audit nilai fisis pada `notebooks/01_akuisisi_audit_data.ipynb`: memastikan rentang $\alpha \in [0, 360^\circ)$, $\delta \in [-90^\circ, 90^\circ]$, $\sigma > 0^\circ$, dan ketiadaan nilai `NaN` (Gate G1).
  * [ ] Menyimpan data bersih hasil kurasi ke `data/processed/`.
  * [ ] Menghasilkan **3 Gambar Utama M1** di `notebooks/02_transformasi_visualisasi.ipynb` dan menyimpannya ke `results/figures/`:
    * *Gambar 1*: Distribusi energi dan *signalness* 348 alert katalog ICECAT-1.
    * *Gambar 2*: Peta bola langit proyeksi Mollweide (koordinat galaktik & ekuatorial) seluruh alert + posisi IC170922A.
    * *Gambar 3*: Sebaran spasial event 9.5 tahun di sekitar radius $5^\circ$ TXS 0506+056.
* **Milestone Minggu 2 (Karakterisasi Latar & Kurva Kumulatif)**:
  * [ ] Mengekstrak data livetime dan densitas event per $\text{deg}^2$ dari `list_of_samples.txt` untuk 6 musim (IC40 s.d. IC86c).
  * [ ] Menghasilkan kurva jumlah kumulatif event terhadap waktu (MJD) vs ekspektasi laju latar belakang konstan ternormalisasi livetime di `notebooks/03_estimasi_latar.ipynb`.
  * [ ] Mengonstruksi histogram kerapatan latar belakang fungsi deklinasi $B(\delta)$.
* **Milestone Minggu 3 (Produksi Gambar Resolusi Tinggi & Formatting Data)**:
  * [ ] Menghasilkan grafik lanskap pemindaian jendela waktu $[t_0, t_0+\Delta t]$ 2D (*heatmap $p$-value*) di `results/figures/`.
  * [ ] Mengompilasi seluruh grafik hasil dengan standar publikasi (resolusi 300 dpi, sumbu berlabel lengkap dengan satuan, teks terbaca jelas).
  * [ ] Memverifikasi bahwa setiap gambar memiliki *caption* mandiri yang berdiri sendiri sesuai Bab 10.2 panduan.
* **Milestone Minggu 4 (Verifikasi Ketertelusuran Data & Lampiran A)**:
  * [ ] Menjalankan uji ketertelusuran (*traceability audit*): memastikan setiap angka di naskah laporan dapat dilacak ke sel notebook atau berkas tabel.
  * [ ] Memfinalisasi naskah **Lampiran A: Ringkasan Audit Kualitas Data (*Data-Quality Log*)** di `report/laporan.tex`.
  * [ ] Menguji replikasi data mentah dan *checksum* pada paket milik kelompok mitra.

---

### 3. 📈 Mochammad Adriansyah Al Rizki (Analis Statistik)
*Fokus Utama: Formulasi Likelihood Poisson, Pemindaian Jendela Waktu, Uji Ketahanan G2, & Koreksi Trial Factor.*

* **Milestone Minggu 1 (Formulasi Matematis & Uji Modul)**:
  * [ ] Mempelajari dan menguji fungsi-fungsi inti di `src/utils.py` melalui `notebooks/00_test_environment.ipynb`.
  * [ ] Memformulasikan fungsi probabilitas Poisson untuk pemindaian jendela waktu:
    $$\mu_b = R_{\text{bkg}} \times \Delta t_{\text{eff}}, \quad P(\ge k \mid \mu_b) = 1 - \sum_{n=0}^{k-1} \frac{\mu_b^n e^{-\mu_b}}{n!}$$
  * [ ] Mengimplementasikan algoritma konversi $p$-value ke signifikansi standar deviasi satu sisi ($\sigma$) menggunakan `scipy.stats.norm.isf`.
* **Milestone Minggu 2 (Pipeline Pemindaian & Uji Ketahanan — Gate G2)**:
  * [ ] Mengembangkan skrip pemindaian grid jendela waktu $[t_0, t_0+\Delta t]$ pada rentang MJD 54500–58000 dan $\Delta t \in [10, 300]\text{ hari}$ di `notebooks/04_inferensi_statistik.ipynb`.
  * [ ] Menjalankan **Uji Ketahanan Pipeline (Gate G2)**:
    * *Null Test*: Menjalankan pemindaian pada data teracak murni, memastikan tidak ada sinyal semu ($\hat{n}_s \approx 0$).
    * *Signal Injection*: Menyuntikkan sinyal sintetis terkluster pada jendela tertentu dan memverifikasi kemampuan kode merekonstruksi parameter input.
* **Milestone Minggu 3 (Analisis Penuh & Simulasi Monte Carlo Koreksi Trial)**:
  * [ ] Mengeksekusi pemindaian pada data riil TXS 0506+056 untuk mengidentifikasi jendela flare terkuat pada akhir 2014 – awal 2015, mencatat parameter optimal: $t_0^{\text{obs}}$, $\Delta t^{\text{obs}}$, $k^{\text{obs}}$, $\mu_b$, $\hat{n}_s$, dan $p_{\text{lokal}}$.
  * [ ] Membangun dan menjalankan simulasi **In-Season Time Scrambling** sebanyak $M \ge 1000$ iterasi di `notebooks/05_ketidakpastian.ipynb`.
  * [ ] Mengonstruksi distribusi empiris $p_{\min}^{\text{null}}$ dan menghitung *post-trial p-value* serta signifikansi akhir ($\sigma_{\text{post}}$).
  * [ ] Mengekspor seluruh parameter statistik final ke `results/tables/hasil_utama.json`.
* **Milestone Minggu 4 (Uji Kepekaan Analisis & Replikasi Statistik)**:
  * [ ] Melakukan analisis sensitivitas terhadap variasi radius seleksi ($r = 4.0^\circ, 5.0^\circ, 6.0^\circ$) dan variasi resolusi grid binning waktu.
  * [ ] Menjalankan pengujian ulang independen (Tahap 4 Replikasi) terhadap angka kunci milik kelompok mitra.
  * [ ] Menulis draf metode inferensi statistik di **Bab 3 (Metode)** dan **Bab 4 (Hasil)**.

---

### 4. 🔬 Muhammad Salman Salim Barabud (Analis Fisika & Penjamin Mutu)
*Fokus Utama: Penegakan Blind Analysis, Validasi Kuantitatif (G3), Interpretasi Fisika Partikel, & Penelaahan Laporan.*

* **Milestone Minggu 1 (Pra-Registrasi & Landasan Teoretis)**:
  * [ ] Memfinalisasi dokumen pra-registrasi di `logs/rencana_analisis.md` sebelum inspeksi data riil: menetapkan koordinat target TXS 0506+056, radius $5.0^\circ$, dan rentang jendela waktu.
  * [ ] Menelaah landasan teori pada buku teks Griffiths (*Elementary Particles* Bab 9 & 10, *Quantum Mechanics* Bab 1 & 2): mekanisme interaksi lemah, produksi radiasi Cherenkov, dan osilasi neutrino.
  * [ ] Membedah makalah acuan *Science (2018)* untuk memetakan parameter kunci yang akan divalidasi.
* **Milestone Minggu 2 (Review Mutu Pipeline & Studi Model Emisi)**:
  * [ ] Melakukan *code review* independen terhadap fungsi pemindaian di `src/utils.py` untuk memastikan tidak ada kebocoran informasi masa depan (*data leakage / look-ahead bias*).
  * [ ] Mempelajari model emisi fisis blazar: interaksi fotohadronik ($p\gamma$) vs hadronik ($pp$), serta konsekuensi rasio fluks neutrino terhadap sinar-gamma.
  * [ ] Memastikan penegakan prinsip analisis buta (*blinded analysis protocol*).
* **Milestone Minggu 3 (Validasi Kuantitatif Gate G3 & Pembekuan)**:
  * [ ] Mengekstrak data resmi kolaborasi IceCube dari `Fig_S4_tabulated.txt` dan `Fig_S5_tabulated.txt` di `notebooks/06_validasi.ipynb`.
  * [ ] Menyusun **Tabel Validasi 6 Kolom** (Gate G3): membandingkan $T_0$, $\Delta T$, $\hat{n}_s$, signifikansi pra-trial ($4.1\sigma$), dan pasca-trial ($3.5\sigma$).
  * [ ] Memformulasikan penjelasan fisis mengenai selisih numerik antara estimasi kelompok dan publikasi resmi (perbedaan jendela kotak vs Gaussian berbobot energi).
  * [ ] Memverifikasi kepatuhan seluruh angka di `results/tables/hasil_utama.json` terhadap batas fisis.
* **Milestone Minggu 4 (Interpretasi Fisika, Jawaban Pertanyaan Wajib, & Simposium)**:
  * [ ] Menyusun draf **Bab 5 (Validasi)**, **Bab 6 (Diskusi dan Keterbatasan)**, dan **Bab 7 (Kesimpulan)** di `report/laporan.tex`.
  * [ ] Menulis jawaban tuntas atas **Pertanyaan Wajib Bab 9.1**, **Sub-Jalur D1 (D1-Q1..Q3)**, dan **Sub-Jalur D2 (D2-Q1..Q3)**.
  * [ ] Melakukan telaah kritis independen terhadap klaim ilmiah laporan (memastikan hierarki klaim proporsional sesuai Bab 10.3).
  * [ ] Menyiapkan naskah dan melatih tim untuk **penjelasan lisan 3 menit (*3-minute oral pitch*)** pada Mini-Simposium Nobel Fisika 2026.

---

## 📅 Roadmap 4 Minggu & Gerbang Mutu (Gates)

```text
MINGGU 1: Fondasi Data & Visualisasi (Gate G0 & G1)
  │── Setup Venv & Cek Modul (Fahmi)
  │── Verifikasi Checksum SHA-256 & Audit Nilai Fisis (Azzam)
  │── Formulasi Matematis Poisson & Verifikasi Modul (Adriansyah)
  └── Pra-Registrasi & Landasan Teori Griffiths (Salman)
  │
MINGGU 2: Model & Pipeline End-to-End (Gate G2)
  │── Integrasi Draf Bab 1 & 2 Laporan (Fahmi)
  │── Normalisasi Livetime & Kurva Kumulatif (Azzam)
  │── Scanning Jendela Poisson & Uji Ketahanan G2 (Adriansyah)
  └── Review Mutu Pipeline & Kajian Model Emisi (Salman)
  │
MINGGU 3: Analisis Penuh, Ketidakpastian, & Validasi (Gate G3)
  │── Integrasi Draf Bab 3 & 4 & Code Freeze v1.0 (Fahmi)
  │── Produksi Gambar 300 dpi & Heatmap 2D (Azzam)
  │── Monte Carlo In-Season Scrambling & hasil_utama.json (Adriansyah)
  └── Validasi Kuantitatif vs Tabel Science 2018 (Salman)
  │
MINGGU 4: Replikasi Silang, Naskah Akhir, & Simposium (Gate G4)
  │── Penyerahan Paket Replikasi G4 & Cetak Poster A1 (Fahmi)
  │── Audit Ketertelusuran Angka & Lampiran A Data Log (Azzam)
  │── Analisis Sensitivitas & Replikasi Kelompok Mitra (Adriansyah)
  └── Penulisan Bab 5-7, Jawaban Pertanyaan Wajib, & Pitch 3 Menit (Salman)
```

---

## 📋 Matriks Pertanyaan Wajib & Penanggung Jawab Jawaban

| Kode | Pertanyaan Wajib Panduan | Intisari Jawaban Ilmiah | PIC Jawaban |
|---|---|---|:---:|
| **D1-Q1** | Mengapa daerah kesalahan posisi yang luas membuat *cross-matching* mudah "berhasil" secara kebetulan? | Luas sudut $\Omega \approx \pi \sigma_{\text{ang}}^2$. Jika kerapatan sumber di langit adalah $\rho$, peluang menemukan sumber kebetulan berskala $\propto \rho \Omega$. Semakin besar $\sigma_{\text{ang}}$, semakin tinggi probabilitas tumpang-tindih acak tanpa korelasi fisis. | **Azzam & Salman** |
| **D1-Q2** | Berapa banyak katalog dan seleksi yang dicoba, dan bagaimana itu memengaruhi interpretasi *p-value*? | Mencoba banyak katalog secara bertahap tanpa pra-registrasi menimbulkan bias *multiple testing*. Setiap kombinasi menambah *trial factor* yang memperbesar peluang mendapatkan kebetulan semu (*inflated significance*). | **Adriansyah & Salman** |
| **D1-Q3** | Apa arti fisis *signalness*, dan mengapa ia bukan probabilitas bahwa sebuah alert berasal dari sumber tertentu? | *Signalness* $=\frac{S}{S+B}$ pada tingkat energi dan deklinasi tertentu, mengukur probabilitas bahwa event bersangkutan berasal dari fluks astrofisika difus versus latar atmosfer. Ini bukan probabilitas asosiasi dengan suatu koordinat sumber spesifik. | **Azzam & Salman** |
| **D2-Q1** | Mengapa pemilihan jendela waktu setelah melihat data merupakan bentuk *trial factor*? | Memilih rentang $[t_0, t_0+\Delta t]$ setelah melihat konsentrasi data adalah bentuk *look-elsewhere effect* temporal. Di antara ribuan kemungkinan jendela acak, salah satu pasti memiliki fluktuasi statistik ke atas secara murni. | **Adriansyah & Salman** |
| **D2-Q2** | Mengapa analisis *time-dependent* jauh lebih peka untuk sumber flaring, dan mengapa scrambling harus *in-season*? | Latar belakang atmosfer terakumulasi linier terhadap waktu ($B \propto \Delta t$). Dengan membatasi jendela pada saat flare ($\Delta t \ll T_{\text{total}}$), rasio sinyal terhadap latar melonjak drastis. Pengacakan harus *in-season* karena efisiensi detektor (IC40 s.d. IC86c) dan livetime sangat bervariasi antar musim. | **Adriansyah & Azzam** |
| **D2-Q3** | Apa yang dapat dan tidak dapat dikatakan tentang korelasi neutrino dengan kilatan sinar-gamma dari satu sumber? | Deteksi neutrino membuktikan keberadaan proton ultra-relativistik (akselerator hadronik). Namun, fluks gamma dan neutrino tidak selalu serempak karena foton gamma berenergi tinggi dapat teredam (*absorbed*) oleh radiasi medan sekitar melalui produksi pasangan ($e^+e^-$). | **Salman & Fahmi** |
| **Umum** | Informasi apa yang hilang akibat respons detektor dirilis terbinning, dan dampaknya pada hasil? | Informasi bentuk sebaran sudut per-event (*point spread function individual*) dan energi kontinu terdegradasi menjadi bin diskrit. Hal ini menyebabkan estimasi parameter spektral fluks memiliki ketidakpastian sistematik tambahan $\sim 10\%$. | **Salman & Adriansyah** |

---

## 🛡️ Daftar Periksa Kepatuhan Integritas & Etika Riset
- [ ] **Tanpa P-Hacking**: Seluruh batas radius ($5^\circ$), rentang jendela, dan jumlah simulasi didokumentasikan di pra-registrasi sebelum menginspeksi signifikansi.
- [ ] **Determinisme Penuh**: Semua sel acak menggunakan `numpy.random.default_rng(seed=42)`.
- [ ] **Ketertelusuran (*Traceability*)**: Tidak ada angka di laporan yang diketik manual tanpa rujukan langsung ke berkas `hasil_utama.json`.
- [ ] **Deklarasi Transparan**: Seluruh alat bantu komputasi dan asisten AI dideklarasikan secara eksplisit di Lampiran B.
- [ ] **Hierarki Klaim yang Proporsional**: Menggunakan terminologi ilmiah baku: *"Data menunjukkan bukti ekses temporal dengan signifikansi pasca-trial sebesar 3.41σ"*, bukan *"Kami membuktikan secara mutlak bahwa TXS 0506+056 adalah satu-satunya sumber"*.

---
*Masterplan individual ini menjadi acuan evaluasi kontribusi mandiri dan penilaian sejawat (peer rating) selama 4 minggu pelaksanaan proyek.*
