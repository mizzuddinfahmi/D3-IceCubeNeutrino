# 🛠️ MASTERPLAN EKSEKUSI & TRACKER OPERASIONAL JALUR D
### Proyek Analisis Data Neutrino IceCube (UAS Fisika Partikel)
**Kelompok:** D3 | **Jalur:** D (D1: ICECAT-1 + D2: TXS 0506+056)  
**Format Laporan Akhir:** LaTeX Tunggal ([`report/laporan.tex`](report/laporan.tex) $\to$ [`report/laporan.pdf`](report/laporan.pdf)) | A4 | TNR 12 | Spasi 1.5  

---

## 📌 Peta Keterhubungan Arsitektur: Pipeline $\to$ Output $\to$ Bab Laporan

```mermaid
graph TD
    classDef rootNode fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef branchD1 fill:#006064,stroke:#00acc1,stroke-width:2px,color:#ffffff;
    classDef branchD2 fill:#1b5e20,stroke:#43a047,stroke-width:2px,color:#ffffff;
    classDef d1Node fill:#e0f7fa,stroke:#00838f,stroke-width:2px,color:#004d40;
    classDef d2Node fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px,color:#1b5e20;
    classDef finalNode fill:#fff3e0,stroke:#ef6c00,stroke-width:2px,color:#b71c1c;

    Root["JALUR D (D1 + D2): Alert & Domain Waktu"]:::rootNode --> D1_Branch["SUB-JALUR D1: Katalog Alert ICECAT-1"]:::branchD1
    Root --> D2_Branch["SUB-JALUR D2: Variabilitas Temporal TXS 0506+056"]:::branchD2

    %% Alur D1
    D1_Branch --> D1_01["D1_01: Audit 348 Alert Track & 4 Grafik Distribusi"]:::d1Node
    D1_01 --> D1_02["D1_02: Cross-match vs Fermi-LAT 4FGL-DR4"]:::d1Node
    D1_02 --> D1_03["D1_03: RA Scrambling (M >= 1000) & p-value"]:::d1Node

    %% Alur D2
    D2_Branch --> D2_00["NB 00: Verifikasi Kernel & Formula Astrometri"]:::d2Node
    D2_00 --> D2_01["NB 01: Audit 6 Musim TXS & Uji Batas Fisis"]:::d2Node
    D2_01 --> D2_02["NB 02: Transformasi Galaktik & 3 Gambar Tonggak M1"]:::d2Node
    D2_02 --> D2_03["NB 03: Normalisasi Livetime & Kurva Kumulatif MJD"]:::d2Node
    D2_03 --> D2_04["NB 04: 2D Window Scan Poisson & Komparasi Time-Integrated"]:::d2Node
    D2_04 --> D2_05["NB 05: In-Season Scrambling (M >= 1000) & Uji Radius"]:::d2Node
    D2_05 --> D2_06["NB 06: Validasi Benchmark vs Science 2018 (Fig S4/S5)"]:::d2Node
    D2_06 --> D2_07["NB 07: Interpretasi Mekanisme pγ & Multi-Messenger"]:::d2Node

    %% Integrasi Akhir
    D1_03 --> Integration["Sintesis Komprehensif Hasil D1 + D2"]:::finalNode
    D2_07 --> Integration
    Integration --> Rep["Replikasi Silang Antar-Kelompok (Gerbang G4)"]:::finalNode
    Rep --> RepDoc["Laporan Akhir Tunggal (report/laporan.pdf | A4 TNR 12 Spasi 1.5)"]:::finalNode
    Rep --> Poster["Poster Ilmiah Mini-Simposium (Ukuran A1 Potret)"]:::finalNode
```

---

## 👥 Roster Tim & Alokasi Spesialisasi (Integrasi D1 + D2)

| Anggota & NIM | Peran Resmi Panduan | Spesialisasi Teknis D1/D2 | Fokus Tanggung Jawab Utama |
|---|---|---|---|
| **Muhammad Izzuddin Fahmi**<br>(182221011) | **Koordinator** | **Integrator D1 + D2** | Menyatukan konsistensi logika D1 dan D2, pra-registrasi radius & parameter waktu, integrasi berkas `report/laporan.tex`, kepatuhan tenggat & manajemen replikasi. |
| **Muhammad Azzam Rahmadani**<br>(182221041) | **Analis Data (D2)** | **Spesialis TXS & Livetime** | Pemuatan data 6 musim, audit rentang MJD (2008–2017), ekstraksi livetime & laju musim, plotting kurva kumulatif waktu ternormalisasi. |
| **Mochammad Adriansyah Al Rizki**<br>(182231047) | **Analis Statistik** | **Spesialis Algoritma Poisson & Scrambling** | Formulasi Poisson jendela waktu, pemindaian grid $[t_0, \Delta t]$, algoritma *in-season time scrambling* (D2) & *RA scrambling* (D1), perhitungan signifikansi post-trial ($\sigma$). |
| **Muhammad Salman Salim Barabud**<br>(182231057) | **Analis Fisika & QA** | **Spesialis Benchmark & Verifikasi Ilmiah** | Interpretasi fotohadronik ($p\gamma$), validasi hasil vs tabel *Science 2018* (`Fig_S4/S5`), penegakan hierarki klaim ilmiah, dan audit ketertelusuran angka (*traceability*). |
| *(D1 Paralel Specialist)* | **Analis Data (D1)** | **Spesialis ICECAT-1 & Cross-match** | Audit 348 alert, 4 grafik distribusi ICECAT-1, pemilihan satu katalog sumber pra-registrasi, perhitungan $N_{\text{cocok}}$, dan evaluasi efek tepi (*boundary effect*). |

---

## 1. Tracker Eksekusi Pipeline Notebook Lengkap

### Pipeline Utama D2 (TXS 0506+056)

| No | Berkas Notebook | Data Masukan | Logika & Metode Komputasi | Berkas Keluaran Kunci | Ditulis ke Bab Laporan | Status |
|:--:|---|---|---|---|---|:---:|
| **00** | [`notebooks/00_test_environment.ipynb`](notebooks/00_test_environment.ipynb) | - | Uji kernel `icecube-uas`, import fungsi `src/utils.py`, unit test formula jarak sudut & probabilitas Poisson | `results/figures/test_env.png` | Prasyarat Teknis | [x] Selesai |
| **01** | [`notebooks/01_akuisisi_audit_data.ipynb`](notebooks/01_akuisisi_audit_data.ipynb) | `data/raw/txs_0506/events_IC*.txt` (6 musim) | Pemuatan 1.257 event mentah, verifikasi SHA-256, audit nilai fisis fasa ($E>0, \sigma>0, \delta\in[-90,90]$), verifikasi MJD (2008–2017), cek missing/NaN | • `data/processed/events_clean.parquet`<br>• `data/processed/season_summary.csv`<br>• `logs/data_quality_log.md` | **Bab 2 (Data):** Deskripsi dataset & tabel audit fasa | [ ] Siap Jalan |
| **02** | [`notebooks/02_transformasi_visualisasi.ipynb`](notebooks/02_transformasi_visualisasi.ipynb) | `events_clean.parquet` | Transformasi koordinat bola langit J2000, filtering event sekitar TXS 0506+056 ($r \le 5^\circ$), pembuatan **3 Gambar Wajib M1**: (1) Histogram $\log_{10}E$, (2) Peta langit sebaran posisi, (3) Sebaran waktu MJD vs energi | • `results/figures/fig01_distribusi_energi.pdf`<br>• `results/figures/fig02_peta_langit_txs.pdf`<br>• `results/figures/fig03_mjd_vs_energi.pdf` | **Bab 2 (Data):** Gambar 1 & Gambar 2 | [ ] Belum |
| **03** | [`notebooks/03_estimasi_latar.ipynb`](notebooks/03_estimasi_latar.ipynb) | `events_clean.parquet` & `list_of_samples.txt` | Ekstraksi *livetime* efektif dan densitas event per $\text{deg}^2$ untuk 6 musim (IC40–IC86c), rekonstruksi kurva kumulatif event terhadap MJD vs laju latar belakang stabil ternormalisasi livetime | • `results/figures/fig04_kurva_kumulatif_mjd.pdf`<br>• `data/processed/bkg_rates.json` | **Bab 3 (Metode: Latar Belakang)** & **Bab 4 (Hasil: Kurva Kumulatif)** | [ ] Belum |
| **04** | [`notebooks/04_inferensi_statistik.ipynb`](notebooks/04_inferensi_statistik.ipynb) | `events_clean.parquet` & `bkg_rates.json` | Pemindaian grid 2D jendela waktu $[t_0, t_0+\Delta t]$ ($\Delta t \in [10, 300]\text{ hari}$), perhitungan probabilitas Poisson $P(\ge k \mid \mu_b)$, penentuan parameter flare lokal terbaik ($t_0^{\text{best}}, \Delta t^{\text{best}}, k, \mu_b, p_{\text{lokal, min}}$) | • `results/figures/fig05_scan_jendela_waktu.pdf`<br>• `data/processed/flare_best_window.json` | **Bab 3 (Metode: Poisson Scan)** & **Bab 4 (Hasil: Parameter Flare)** | [ ] Belum |
| **05** | [`notebooks/05_ketidakpastian.ipynb`](notebooks/05_ketidakpastian.ipynb) | `events_clean.parquet` & `flare_best_window.json` | Simulasi Monte Carlo *in-season time scrambling* ($M \ge 1.000\times$), pembentukan distribusi $H_0$, koreksi *trial factor*, perhitungan $p_{\text{post-trial}}$ dan signifikansi $\sigma$, uji kepekaan variasi radius ($4^\circ, 5^\circ, 6^\circ$) | • `results/figures/fig06_distribusi_trial_null.pdf`<br>• `results/tables/hasil_utama.json` | **Bab 3 (Metode: Scrambling)** & **Bab 4 (Hasil: Signifikansi $\sigma$)** | [ ] Belum |
| **06** | [`notebooks/06_validasi.ipynb`](notebooks/06_validasi.ipynb) | `hasil_utama.json`, `Fig_S4_tabulated.txt`, & `Fig_S5_tabulated.txt` | Perbandingan kuantitatif hasil kelompok vs data resmi paper *Science 361, 147 (2018)*: periode flare (MJD 56937–57096 / ~158 hari), jumlah event berlebih ($13 \pm 5$), dan signifikansi ~3.5$\sigma$ | • `results/figures/fig07_validasi_science2018.pdf`<br>• `results/tables/tabel_validasi.tex` | **Bab 5 (Validasi):** Tabel komparasi & evaluasi selisih | [ ] Belum |
| **07** | [`notebooks/07_interpretasi_fisika.ipynb`](notebooks/07_interpretasi_fisika.ipynb) | Seluruh berkas hasil & tabel | Sintesis fisis mekanisme fotohadronik ($p\gamma$), korelasi multi-messenger sinar gamma Fermi-LAT vs neutrino IceCube, perumusan jawaban 3 pertanyaan wajib Jalur D & pertanyaan wajib Bab 9.1 | • `results/tables/ringkasan_fisis.json` | **Bab 1 (Pendahuluan)**, **Bab 6 (Diskusi & Keterbatasan)**, & **Bab 7 (Kesimpulan)** | [ ] Belum |

### Pipeline Pendamping D1 (ICECAT-1 Alert & Cross-match)

| No | Berkas Notebook | Data Masukan | Logika & Metode Komputasi | Berkas Keluaran Kunci | Ditulis ke Bab Laporan | Status |
|:--:|---|---|---|---|---|:---:|
| **D1_01** | `notebooks/D1/01_icecat_audit.ipynb` | `data/raw/icecat_1/IceCube_Gold_Bronze_Tracks.csv` | Audit 348 alert track, rentang MJD, distribusi energi, signalness, dan luas daerah kesalahan, evaluasi format radius vs kontur | • `data/processed/icecat_clean.parquet`<br>• `results/figures/d1_distribusi_alert.pdf` | **Bab 2 (Data):** Bagian Alert ICECAT-1 | [ ] Siap Jalan |
| **D1_02** | `notebooks/D1/02_crossmatch.ipynb` | `icecat_clean.parquet` & Katalog Blazar/AGN | Pra-registrasi satu katalog sumber (misal Fermi 4FGL), algoritma cross-match spasial daerah kesalahan alert, perhitungan $N_{\text{cocok}}^{\text{obs}}$, analisis *boundary effect* | • `data/processed/matches_observed.json`<br>• `results/figures/d1_peta_crossmatch.pdf` | **Bab 3 (Metode: Cross-match D1)** & **Bab 4 (Hasil)** | [ ] Belum |
| **D1_03** | `notebooks/D1/03_ra_scrambling.ipynb` | `icecat_clean.parquet` & `matches_observed.json` | Randomisasi RA alert ($M \ge 1.000\times$) mempertahankan deklinasi & error region, pembentukan distribusi $N_{\text{cocok}}^{\text{scrambled}}$, penentuan $p$-value spasial D1 | • `results/figures/d1_ra_scrambling_null.pdf`<br>• `results/tables/hasil_d1_crossmatch.json` | **Bab 4 (Hasil D1)** & **Bab 6 (Diskusi)** | [ ] Belum |

---

## 2. Struktur Penulisan Naskah Laporan Akhir Tunggal ([`report/laporan.tex`](report/laporan.tex))

Semua penulisan laporan difokuskan pada **satu berkas tunggal** [`report/laporan.tex`](report/laporan.tex) (menghasilkan [`report/laporan.pdf`](report/laporan.pdf)). Berkas ini sudah memuat sampul resmi UNAIR dan format artikel 6–8 halaman isi (A4, Times New Roman 12, spasi 1.5).

Berikut pembagian konten per bab sesuai panduan resmi:

| Bagian / Bab Laporan | Target Halaman | Konten yang Ditulis | Sumber Angka / Gambar dari Notebook | Status Tulis |
|---|:---:|---|---|:---:|
| **Halaman Sampul** | 1 halaman | Judul resmi, logo UNAIR, nama 4 anggota + NIM, Dosen Pengampu | Template resmi | [x] Selesai |
| **Judul & Abstrak** | 0.3 halaman | $\le 150$ kata: motivasi alert & flare TXS 0506+056, data 9.5 tahun, metode Poisson & scrambling, hasil jendela flare, $\hat{n}_s$, signifikansi $\sigma$, kesimpulan | Ringkasan dari `hasil_utama.json` & `hasil_d1_crossmatch.json` | [ ] Draf siap |
| **Bab 1: Pendahuluan** | 0.5 halaman | Latar belakang Hadiah Nobel Fisika 2026 (Francis Halzen), observatorium IceCube, keunikan blazar TXS 0506+056, pentingnya analisis domain waktu & alert multi-messenger | `notebooks/07_interpretasi_fisika.ipynb` & Panduan Bab 1 | [ ] Draf siap |
| **Bab 2: Data** | 1.0 halaman | Deskripsi 6 musim TXS (IC40 s.d. IC86c), katalog ICECAT-1 (348 alert), rentang MJD (54567–58057), variabel fisis, audit data mentah & checksum (G0/G1), batas penggunaan data rilis publik | `notebooks/01` (audit), `notebooks/02` (Gambar 1 & 2), & `notebooks/D1/01` | [ ] Menunggu NB01 |
| **Bab 3: Metode** | 1.5 halaman | (1) Kriteria seleksi sudut di sekitar TXS 0506+056, (2) Karakterisasi latar belakang ternormalisasi livetime musim, (3) Formulasi probabilitas Poisson jendela waktu geser, (4) Prosedur *in-season time scrambling* (D2), (5) Prosedur cross-match & *RA scrambling* (D1) | `notebooks/03`, `notebooks/04`, `notebooks/05`, & `notebooks/D1/02-03` | [ ] Menunggu NB03-05 |
| **Bab 4: Hasil** | 2.0 halaman | (1) Kurva kumulatif event terhadap waktu (terlihat tanjakan curam akhir 2014), (2) Hasil pemindaian jendela: parameter flare optimal ($t_0, \Delta t, k, \mu_b, \hat{n}_s$), (3) Distribusi $H_0$ hasil scrambling, $p_{\text{post-trial}}$, dan signifikansi akhir $\sigma$, (4) Hasil cross-match $N_{\text{cocok}}$ alert D1 | `notebooks/03` (Fig 4), `notebooks/04` (Fig 5), `notebooks/05` (Fig 6 & `hasil_utama.json`), `notebooks/D1/03` | [ ] Menunggu NB04-05 |
| **Bab 5: Validasi** | 1.0 halaman | Tabel perbandingan kuantitatif hasil kelompok kami vs publikasi resmi *Science 361, 147 (2018)* (periode MJD 56937–57096, $\sim 158$ hari, $13 \pm 5$ event, $\sim 3.5\sigma$). Penjelasan fisis selisih numerik & evaluasi Gate G3 | `notebooks/06` (Fig 7 & `tabel_validasi.tex`) | [ ] Menunggu NB06 |
| **Bab 6: Diskusi & Keterbatasan** | 1.0 halaman | (1) Interpretasi fisis mekanisme $p\gamma$ multi-messenger, (2) Analisis kepekaan terhadap variasi radius, (3) **Jawaban 4 Pertanyaan Wajib Jalur D** (trial window, in-season scrambling, klaim gamma-neutrino, boundary effect D1), (4) **Jawaban Pertanyaan Wajib Bab 9.1** (keterbatasan binning data publik), (5) Deklarasi alat bantu/AI | `notebooks/07_interpretasi_fisika.ipynb` & `ROADMAP_JALUR_D.md` Bab 5 | [ ] Menunggu NB07 |
| **Bab 7: Kesimpulan** | 0.3 halaman | Rangkuman temuan: bukti letupan neutrino historis TXS 0506+056 pada akhir 2014–awal 2015, korelasi alert ICECAT-1, signifikansi yang diperoleh, serta apa yang tidak dapat disimpulkan | Sintesis seluruh hasil | [ ] Belum |
| **Daftar Pustaka** | - | Sitasi resmi data publik IceCube, paper Science 2018 (flare & alert), paper katalog ICECAT-1, Fermi-LAT 4FGL, paper Nobel 2026 | Format IEEE/penomoran standar panduan | [x] Siap di LaTeX |
| **Lampiran (Di luar batas hal)** | 1–2 halaman | **Lampiran A:** Data-Quality Log lengkap (G0 & G1)<br>**Lampiran B:** Log presensi pertemuan kelompok | `logs/data_quality_log.md` & `logs/log_kerja.md` | [ ] Terintegrasi |

---

## 3. Checklist Gerbang Mutu Resmi Panduan (Gates G0 s.d. G4)

### 🚪 Gerbang G0 & G1: Fondasi & Kualitas Data (Target Minggu 1)
- [x] **G0:** Seluruh berkas data `data/raw/txs_0506` dan `icecat_1` dapat dibuka tanpa galat format.
- [x] **G0:** Satuan dan definisi kolom dipahami ($\text{MJD}, \text{Ra\_deg}, \text{Dec\_deg}, \text{Unc\_deg}, \log_{10}(E_{\text{reco}})$).
- [x] **G0:** Checksum SHA-256 tercatat lengkap di `logs/checksum_data_mentah.txt`.
- [ ] **G1:** Audit data mencatat jumlah baris total (1.257 event TXS + 348 alert ICECAT-1), rentang nilai fisis, verifikasi ketiadaan nilai korup/NaN/duplikat via Notebook 01 & D1_01.
- [ ] **G1:** 3 Gambar awal M1 tersimpan di `results/figures/` dan log kualitas data final diperbarui di `logs/data_quality_log.md`.
- [ ] **G1:** Rencana pra-registrasi radius pencarian TXS 0506+056 dan katalog sumber D1 terdokumentasi di `logs/rencana_analisis.md`.

### 🚪 Gerbang G2: Keandalan Model & Pipeline (Target Minggu 2)
- [ ] Pipeline pemindaian jendela waktu Poisson berjalan *end-to-end* tanpa intervensi manual via Notebook 04.
- [ ] Pipeline cross-match spasial ICECAT-1 berjalan *end-to-end* via Notebook D1_02.
- [ ] **Null Test:** Pada data waktu yang diacak murni (*in-season scrambled*), tidak ditemukan lonjakan sinyal palsu yang signifikan.
- [ ] **Signal Injection:** Pipeline mampu mendeteksi letupan sinyal buatan yang disuntikkan secara sengaja.
- [ ] Seed acak (`SEED = 42`) ditetapkan dan konsisten di seluruh kode.

### 🚪 Gerbang G3: Analisis Penuh & Code Freeze (Target Minggu 3)
- [ ] Simulasi *time-scrambling* minimal 1.000 iterasi selesai dijalankan via Notebook 05.
- [ ] Simulasi *RA scrambling* D1 minimal 1.000 iterasi selesai dijalankan via Notebook D1_03.
- [ ] Nilai signifikansi post-trial ($\sigma$) terhitung dan tersimpan di `results/tables/hasil_utama.json`.
- [ ] Kurva kumulatif dan kurva flare divalidasi terhadap data resmi `Fig_S4_tabulated.txt` dan `Fig_S5_tabulated.txt` via Notebook 06.
- [ ] **Code Freeze:** Seluruh sel notebook dijalankan berurutan (*Restart & Run All*) tanpa error dan diberi tag versi `v1.0`.

### 🚪 Gerbang G4: Replikasi & Finalisasi Laporan (Target Minggu 4)
- [ ] Notebook berhasil dijalankan oleh kelompok mitra dalam uji replikasi silang (D1 $\leftrightarrow$ D2).
- [ ] Laporan akhir di [`report/laporan.tex`](report/laporan.tex) terisi lengkap (6–8 halaman isi A4, TNR 12 spasi 1.5) dan dikompilasi ke [`report/laporan.pdf`](report/laporan.pdf).
- [ ] Seluruh angka di naskah laporan terlacak ke sel notebook aktif atau tabel JSON (*traceability audit*).
- [ ] Poster ilmiah ukuran A1 potret siap untuk mini-simposium.

---

## 🚀 Status Pengerjaan Terkini:
- **Gerbang G0:** **LULUS (100%)**
- **Langkah Tindakan Saat Ini:** Mengeksekusi **Notebook 01** (`notebooks/01_akuisisi_audit_data.ipynb`) untuk membersihkan data 6 musim, menghasilkan `season_summary.csv`, dan menyelesaikan **Gerbang G1**.
