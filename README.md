# 🌌 Proyek Analisis Data Neutrino IceCube — Kelompok D3
### Penyelidikan Asosiasi Spasial Multi-Messenger: Katalog Alert ICECAT-1 & Cross-Match Sinar-Gamma Fermi-LAT
**Mata Kuliah:** Fisika Partikel (UAS) | **Program Studi S-1 Fisika, FST, Universitas Airlangga**  
**Tema Ilmiah:** Hadiah Nobel Fisika 2026 (*Francis Halzen — IceCube Neutrino Observatory*)  
**Dosen Pengampu:** Andi Hamim Zaidan, S.Si., M.Sc., Ph.D.  
**Kelompok:** D3 | **Sub-Jalur Resmi:** D1 (Katalog Alert ICECAT-1 dan *Cross-Match* Sumber Astrofisika)  

---

## 👥 Roster Tim Peneliti & Alokasi Peran

| No | Nama Peneliti | NIM | Peran Resmi Panduan | Spesialisasi Teknis Analisis |
|:--:|---|:---:|---|---|
| 1 | **Muhammad Izzuddin Fahmi** | 182221011 | **Koordinator Tim** | Pra-registrasi, manajemen repositori Git, integrasi laporan LaTeX modular, penjaminan replikasi silang dengan Kelompok D1. |
| 2 | **Muhammad Azzam Rahmadani** | 182221041 | **Analis Data Primer** | Audit kualitas data ICECAT-1 (G0/G1), transformasi astrometri galaktik, perenderan 4 grafik distribusi wajib & peta Mollweide. |
| 3 | **Mochammad Adriansyah Al Rizki** | 182231047 | **Analis Statistik** | Algoritma *cross-match* spasial geosentris, simulasi Monte Carlo pengacakan Asensio Rekta (RA Scrambling $M \ge 1.000$), penentuan $p$-value empiris. |
| 4 | **Muhammad Salman Salim Barabud** | 182231057 | **Analis Fisika** | Kurasi katalog blazar Fermi-LAT 4FGL via VizieR, pemodelan fotohadronik ($p\gamma$), perumusan jawaban pertanyaan wajib. |
| 5 | **Wanda Aisyah** | 182231021 | **Penjamin Mutu (QA)** | Audit ketertelusuran angka laporan (*traceability audit*), validasi benchmark kuantitatif vs ApJS 2023, pengujian *cross-machine* & paket replikasi. |

---

## 🗺️ Peta Arsitektur Pipeline Analisis Jalur D1

```mermaid
graph TD
    classDef rootNode fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef d1Node fill:#004d40,stroke:#00796b,stroke-width:2px,color:#ffffff;
    classDef stepNode fill:#1b5e20,stroke:#388e3c,stroke-width:2px,color:#ffffff;
    classDef finalNode fill:#b71c1c,stroke:#e53935,stroke-width:2px,color:#ffffff;

    Root["JALUR D1: Katalog Alert ICECAT-1 & Cross-Match Sumber"]:::rootNode --> NB00["NB 00: Verifikasi Dependensi & Formula Bola"]:::d1Node
    NB00 --> NB01["NB 01: Audit 348 Alert Track ICECAT-1 (G0 & G1)"]:::d1Node
    NB01 --> NB02["NB 02: Transformasi Galaktik, 4 Gambar Wajib D1 & Mollweide"]:::d1Node
    NB02 --> NB03["NB 03: Kurasi Katalog Blazar Fermi-LAT 4FGL via VizieR"]:::stepNode
    NB03 --> NB04["NB 04: Algoritma Cross-Match Spasial (Hitung N_cocok)"]:::stepNode
    NB04 --> NB05["NB 05: Simulasi Monte Carlo RA Scrambling (M >= 1000) & p-value"]:::stepNode
    NB05 --> NB06["NB 06: Analisis Lanjutan [L] (Bobot Signalness & Flux-Cuts)"]:::d1Node
    NB06 --> NB07["NB 07: Interpretasi Multi-Messenger & Jawaban Pertanyaan Wajib"]:::d1Node

    %% Output Laporan
    NB02 --> OutFig["results/figures/fig01 s.d. fig04\n(4 Gambar Distribusi Wajib)"]:::finalNode
    NB04 --> OutMatch["data/processed/matches_observed.json\n(Daftar Pasangan Cocok)"]:::finalNode
    NB05 --> OutStat["results/tables/hasil_d1_crossmatch.json\nfig05_histogram_scrambling.pdf"]:::finalNode
    NB06 --> OutAdv["results/tables/tabel_validasi.tex\n(Validasi vs ApJS 2023)"]:::finalNode

    OutFig --> Laporan["Laporan Akhir Tunggal (doc/report/laporan.pdf)\n& Poster Ilmiah A1 Mini-Simposium"]:::finalNode
    OutStat --> Laporan
    OutAdv --> Laporan
```

---

## 📂 Struktur Direktori Repositori

```text
uas/
├── README.md                      <-- Ringkasan proyek & panduan navigasi cepat
├── requirements.txt               <-- Dependensi Python (numpy, scipy, astropy, pandas, matplotlib)
├── setup.sh                       <-- Otomasi inisialisasi lingkungan virtualenv
├── doc/
│   ├── MASTERPLAN.md              <-- Rencana kerja 4 minggu, deliverables & status gerbang G0-G4
│   ├── ROADMAP_JALUR_D.md         <-- Teori fisika neutrino, astrometri & simulasi tanya-jawab ujian
│   ├── PANDUAN_KOLABORASI_GIT.md  <-- SOP pencegahan konflik Git & alur Pull Request tim
│   ├── Panduan_*.md / *.pdf       <-- Panduan proyek resmi mata kuliah Fisika Partikel
│   ├── team/                      <-- Rencana kerja individual per anggota (5 file)
│   │   ├── 01_muhammad_izzuddin_fahmi.md
│   │   ├── 02_muhammad_azzam_rahmadani.md
│   │   ├── 03_mochammad_adriansyah_al_rizki.md
│   │   ├── 04_muhammad_salman_salim_barabud.md
│   │   └── 05_wanda_aisyah.md
│   └── report/                    <-- Laporan akademik resmi format LaTeX tunggal (A4 TNR 12 spasi 1.5)
│       ├── laporan.tex            <-- Induk naskah artikel utama
│       ├── sections/              <-- Sub-bab modular per anggota tim
│       └── logo-unair.png
├── notebooks/                     <-- 7 Notebook sekuensial analisis Jalur D1
│   ├── README.md                  <-- Panduan detail alur data, input, dan output notebook
│   ├── 00_test_environment.ipynb
│   ├── 01_akuisisi_audit_data.ipynb
│   ├── 02_transformasi_visualisasi.ipynb
│   ├── 03_estimasi_latar.ipynb
│   ├── 04_inferensi_statistik.ipynb
│   ├── 05_ketidakpastian.ipynb
│   ├── 06_validasi.ipynb
│   └── 07_interpretasi_fisika.ipynb
├── src/
│   ├── utils.py                   <-- Fungsi pembantu: astrometri bola & pembantu statistik
│   └── convert_pdf_to_md.py
├── logs/
│   ├── rencana_analisis.md        <-- Pra-registrasi resmi pra-unblinding (DIBEKUKAN)
│   ├── data_quality_log.md        <-- Log audit mutu data mentah Gerbang G0 & G1
│   ├── checksum_data_mentah.txt   <-- Hash kriptografis SHA-256 data primer
│   └── log_kerja.md               <-- Presensi rapat mingguan & catatan kontribusi anggota
└── data/                          <-- Direktori data (diabaikan dari Git via .gitignore)
    ├── raw/icecat/
    └── processed/
```

---

## 🚀 Panduan Memulai Cepat (*Quick Start*) & Estimasi Waktu Eksekusi

Sesuai daftar periksa replikasi **Lampiran G** Panduan Proyek, seluruh notebook analisis dirancang memakai jalur relatif terhadap akar proyek (`uas/`) sehingga dapat dijalankan berurutan tanpa intervensi manual (*Restart & Run All*):

```bash
# 1. Kloning repositori & masuk ke direktori proyek
git clone git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git
cd D3-IceCubeNeutrino

# 2. Siapkan lingkungan Python 3.12 (dependensi terkunci di requirements.txt)
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Verifikasi integritas checksum berkas data mentah
sha256sum -c logs/checksum_data_mentah.txt
```

### Urutan Eksekusi Pipeline (`notebooks/00` s.d. `07`) & Perkiraan Waktu

| Urutan | Berkas Notebook | Fungsi Utama | Keluaran Utama | Estimasi Waktu |
|:---:|---|---|---|:---:|
| 0 | `00_test_environment.ipynb` | Uji dependensi & formula jarak bola | `results/figures/test_env.png` | ~2 detik |
| 1 | `01_akuisisi_audit_data.ipynb` | Verifikasi SHA-256, audit 348 alert ICECAT-1 (G0/G1) | `data/processed/icecat_clean.parquet`, `ringkasan_audit_icecat.json` | ~3 detik |
| 2 | `02_transformasi_visualisasi.ipynb` | Konversi galaktik $(l,b)$ & 6 grafik distribusi wajib M1 | `results/figures/fig00` s.d. `fig04b`, `icecat_transformed.parquet` | ~4 detik |
| 3 | `03_estimasi_latar.ipynb` | Latar $B(\delta)$ & kurasi 3.933 blazar Fermi 4FGL-DR4 | `data/processed/fermi_4fgl_curated.parquet`, `fig04c`, `fig04d` | ~3 detik (offline XML) |
| 4 | `04_inferensi_statistik.ipynb` | *Null Test*, uji suntik sinyal, & $N_{\text{cocok}}^{\text{obs}}$ (G2) | `matches_observed.json`, `hasil_m2_crossmatch_awal.json`, `fig04e` | ~8 detik |
| 5 | `05_ketidakpastian.ipynb` | RA Scrambling $M=10.000$, *bootstrap*, & kepekaan radius | `hasil_d1_crossmatch.json`, `fig05_histogram_scrambling.pdf`, `fig05b` | ~25 detik |
| 6 | `06_validasi.ipynb` | Analisis `[L]` (*Signalness*, *Flux-Cuts*, PSF) & tabel validasi | `tabel_validasi.tex`, `hasil_validasi_d1.json`, `fig06` | ~45–60 detik |
| 7 | `07_interpretasi_fisika.ipynb` | Perhitungan fisika $p\gamma$, osilasi, & jawaban pertanyaan wajib | `ringkasan_interpretasi_dan_kunci.json` | ~3 detik |

**Total waktu eksekusi berurutan penuh:** **~1,5–2 menit** pada CPU standar (dapat dieksekusi otomatis memakai `jupyter nbconvert --to notebook --execute`). Panduan replikasi lengkap untuk Kelompok D1 tersedia di [`doc/PAKET_REPLIKASI_D1.md`](doc/PAKET_REPLIKASI_D1.md).

---

## 📜 Kepatuhan Standar Etika & Reproduksibilitas Ilmiah
1. **Pra-Registrasi Terkunci:** Parameter pembanding katalog dan ambang seleksi sudut dikunci tertulis di [`logs/rencana_analisis.md`](logs/rencana_analisis.md) sebelum data diuji untuk mencegah *look-elsewhere effect* dan *p-hacking*.
2. **Kompilasi Laporan Bebas Konflik:** Dokumen laporan akademik [`doc/report/laporan.tex`](doc/report/laporan.tex) terbagi modular per bab, menjamin batas panjang 6–8 halaman isi sesuai ketentuan Bab 10 Panduan Resmi Departemen Fisika UNAIR.
3. **Replikasi Silang (Gerbang G4):** Repositori dirancang siap ditukar dan direplikasi secara penuh oleh **Kelompok D1** pada minggu ke-4 proyek.
