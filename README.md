# 🌌 Proyek Analisis Data Neutrino IceCube — Jalur D3
### Alert Real-Time ICECAT-1 & Analisis Domain Waktu Blazar TXS 0506+056
**Mata Kuliah:** Fisika Partikel (UAS) | **Program Studi S-1 Fisika, FST, Universitas Airlangga**  
**Tema Ilmiah:** Hadiah Nobel Fisika 2026 (*Francis Halzen — IceCube Neutrino Observatory*)  
**Dosen Pengampu:** Andi Hamim Zaidan, S.Si., M.Sc., Ph.D.  
**Kelompok:** D3 (Integrasi Sub-Jalur D1 + D2)  

---

## 👥 Roster Tim Peneliti & Alokasi Peran

| No | Nama Peneliti | NIM | Peran Resmi Panduan | Spesialisasi Teknis Analisis |
|:--:|---|:---:|---|---|
| 1 | **Muhammad Izzuddin Fahmi** | 182221011 | **Koordinator Tim** | Integrator D1+D2, arsitektur Git, penyusunan laporan LaTeX tunggal, manajemen replikasi silang. |
| 2 | **Muhammad Azzam Rahmadani** | 182221041 | **Analis Data (D1 & D2)** | Kurasi data 6 musim TXS & 348 alert ICECAT-1, audit livetime & laju detektor, plotting kurva kumulatif & 4 grafik distribusi. |
| 3 | **Mochammad Adriansyah Al Rizki** | 182231047 | **Analis Statistik (D1 & D2)** | Formulasi 2D window scan Poisson, komparasi *time-integrated* vs *time-dependent*, algoritma *in-season scrambling* & *RA scrambling*. |
| 4 | **Muhammad Salman Salim Barabud** | 182231057 | **Analis Fisika & QA** | Eksekusi cross-match Fermi-LAT 4FGL, interpretasi fotohadronik ($p\gamma$), validasi benchmark vs *Science 2018*, audit ketertelusuran angka. |

---

## 🗺️ Peta Arsitektur Pipeline & Keterhubungan Hasil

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

## 🧭 Navigasi Dokumen Kunci Proyek (Hub Utama)

Proyek ini dikelola dengan prinsip ketertelusuran ilmiah (*scientific traceability*) melalui tiga pilar dokumen perencanaan:

1. 🛠️ [**`MASTERPLAN.md`**](MASTERPLAN.md) — Rencana operasional, timeline mingguan, matriks tanggung jawab, dan tracker kepatuhan gerbang mutu (*Gates G0–G4*).
2. 📘 [**`ROADMAP_JALUR_D.md`**](ROADMAP_JALUR_D.md) — Panduan teoritis, mekanisme produksi fotohadronik ($p\gamma$), formulasi Poisson & scrambling, serta jawaban komprehensif atas seluruh pertanyaan wajib panduan.
3. 📋 [**`logs/rencana_analisis.md`**](logs/rencana_analisis.md) — **Dokumen Pra-Registrasi Resmi (DIBEKUKAN)** sebelum *unblinding* data nyata (mengunci katalog Fermi-LAT 4FGL-DR4 dan radius pencarian TXS $r_{\text{cut}} = 5{,}0^\circ$).
4. 📓 [**`notebooks/README.md`**](notebooks/README.md) — Spesifikasi arsitektur teknis 11 notebook, alur, input, output, dan pseudocode detail.
5. 📜 [**SOP Siklus Eksekusi Notebook**](file:///home/azzam/.gemini/antigravity/brain/475b89a0-c008-4c17-b36d-b15287b823b2/sop_protokol_eksekusi_notebook.md) — Protokol 5 tahap eksekusi kode, verifikasi keselarasan dokumen acuan, dan pencatatan log.

---

## 📓 Katalog Berkas Notebook (11 Berkas)

Jalankan notebook secara berurutan sesuai alur pipeline analisis:

### Bagian A: Pipeline Utama (D2 — Variabilitas Temporal TXS 0506+056)
| No | Berkas Notebook | Peran & Tujuan Analisis | Luaran Kunci | Kait Laporan |
|:--:|---|---|---|:---:|
| 00 | [`notebooks/00_test_environment.ipynb`](notebooks/00_test_environment.ipynb) | Uji kesiapan kernel `icecube-uas`, dependensi, modul `src/utils.py`, dan formula astrometri. | `test_env.png` | Prasyarat Teknis |
| 01 | [`notebooks/01_akuisisi_audit_data.ipynb`](notebooks/01_akuisisi_audit_data.ipynb) | Pemuatan 6 musim TXS (1.257 event), verifikasi checksum SHA-256, audit batas fisis & ketiadaan NaN. | `events_clean.parquet`, `season_summary.csv` | Bab 2 (Data) |
| 02 | [`notebooks/02_transformasi_visualisasi.ipynb`](notebooks/02_transformasi_visualisasi.ipynb) | Konversi koordinat galaktik, seleksi radius $r \le 5{,}0^\circ$, dan pembuatan 3 Gambar Utama Tonggak M1. | `fig01` s.d. `fig03.pdf` | Bab 2 (Data) |
| 03 | [`notebooks/03_estimasi_latar.ipynb`](notebooks/03_estimasi_latar.ipynb) | Ekstraksi *livetime* musim dari `list_of_samples.txt`, laju latar stabil $R_{\text{bkg}}^s$, dan kurva kumulatif waktu. | `bkg_rates.json`, `fig04_kurva_kumulatif_mjd.pdf` | Bab 3 & Bab 4 |
| 04 | [`notebooks/04_inferensi_statistik.ipynb`](notebooks/04_inferensi_statistik.ipynb) | 2D Window Scan Poisson $[t_0, \Delta t]$ & komparasi wajib signifikansi *time-integrated* 9,5 tahun. | `flare_best_window.json`, `fig05_scan_jendela_waktu.pdf` | Bab 3 & Bab 4 |
| 05 | [`notebooks/05_ketidakpastian.ipynb`](notebooks/05_ketidakpastian.ipynb) | *In-season time scrambling* Monte Carlo ($M \ge 1.000$), koreksi trial factor, uji kepekaan radius ($4^\circ, 5^\circ, 6^\circ$). | `hasil_utama.json`, `fig06_distribusi_trial_null.pdf` | Bab 3 & Bab 4 |
| 06 | [`notebooks/06_validasi.ipynb`](notebooks/06_validasi.ipynb) | Benchmark kuantitatif & overlay kurva rekonstruksi vs data resmi *Science 2018* (`Fig_S4/S5`). | `fig07_validasi_science2018.pdf`, `tabel_validasi.tex` | Bab 5 (Validasi) |
| 07 | [`notebooks/07_interpretasi_fisika.ipynb`](notebooks/07_interpretasi_fisika.ipynb) | Sintesis fisis mekanisme fotohadronik ($p\gamma$), korelasi multi-messenger, dan jawaban pertanyaan wajib. | `ringkasan_fisis.json` | Bab 1, 6 & 7 |

### Bagian B: Modul Pendamping (D1 — Katalog Alert ICECAT-1 & Cross-Match)
| No | Berkas Notebook | Peran & Tujuan Analisis | Luaran Kunci | Kait Laporan |
|:--:|---|---|---|:---:|
| D1-01 | [`notebooks/D1_01_icecat_audit.ipynb`](notebooks/D1_01_icecat_audit.ipynb) | Audit 348 alert track katalog ICECAT-1 & pembuatan 4 gambar distribusi khusus D1. | `icecat_clean.parquet`, `d1_fig01` s.d. `d1_fig04.pdf` | Bab 2 (Data) |
| D1-02 | [`notebooks/D1_02_crossmatch.ipynb`](notebooks/D1_02_crossmatch.ipynb) | Pencocokan spasial alert vs Fermi-LAT 4FGL-DR4 ($\psi \le r_{\text{err}}$) & evaluasi *boundary effect*. | `matches_observed.json`, `d1_peta_crossmatch.pdf` | Bab 3 & Bab 4 |
| D1-03 | [`notebooks/D1_03_ra_scrambling.ipynb`](notebooks/D1_03_ra_scrambling.ipynb) | Pengacakan Right Ascension ($M \ge 1.000$), evaluasi $N_{\text{cocok}}^{\text{scrambled}}$, dan signifikansi spasial D1. | `hasil_d1_crossmatch.json`, `d1_fig05_histogram_scrambling_ncocok.pdf` | Bab 4 & Bab 6 |

---

## 🚪 Status Pemenuhan Gerbang Mutu (Gates G0 s.d. G4)

| Gerbang | Status | Keterangan Pemenuhan |
|:---:|:---:|---|
| **G0** | **LULUS (100%)** ✅ | Seluruh data mentah 6 musim TXS & 348 alert ICECAT-1 dapat dibuka; checksum SHA-256 tercatat di `logs/checksum_data_mentah.txt`. |
| **G1** | **SEDANG BERJALAN** 🟡 | Dokumen pra-registrasi telah dikunci (`logs/rencana_analisis.md`). Notebook 00 telah sukses; pengerjaan audit data (NB 01 & D1_01) sedang aktif. |
| **G2** | **MENUNGGU** ⚪ | Pipeline 2D window scan Poisson & cross-match berjalan end-to-end; verifikasi lulus uji null test sintetik. |
| **G3** | **MENUNGGU** ⚪ | Simulasi scrambling $M \ge 1.000$ selesai; validasi vs Science 2018 terkonfirmasi; pembekuan kode (*Code Freeze v1.0*). |
| **G4** | **MENUNGGU** ⚪ | Replikasi silang antar-kelompok sukses; naskah laporan LaTeX 6–8 halaman dan poster ilmiah A1 selesai dikompilasi. |

---

## 🚀 Panduan Setup Lingkungan & Eksekusi Reproduksibel

### 1. Kloning Repositori & Koneksi SSH
```bash
git clone git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git
cd D3-IceCubeNeutrino
```

### 2. Inisialisasi Lingkungan Virtual Python
Skrip otomatis telah disediakan untuk Linux/macOS:
```bash
bash setup.sh
```

Atau instalasi manual:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name icecube-uas --display-name "IceCube-UAS (Python 3.12)"
```

### 3. Pemilihan Kernel di VS Code / JupyterLab
Saat membuka berkas `.ipynb` di folder `notebooks/`, pilih kernel **IceCube-UAS (Python 3.12)** pada menu *Select Kernel* di pojok kanan atas.

---

## 📁 Struktur Direktori Proyek

```text
uas/
├── README.md                      # Dokumentasi komprehensif repositori proyek
├── MASTERPLAN.md                  # Rencana eksekusi, timeline & pelacak operasional tim
├── ROADMAP_JALUR_D.md             # Panduan teoritis & strategi penguasaan materi ilmiah
├── requirements.txt               # Versi pasti dependensi Python
├── setup.sh                       # Skrip bash inisialisasi lingkungan virtual & kernel
├── data/
│   ├── raw/                       # Data mentah IceCube & rilis publik (read-only)
│   └── processed/                 # Data hasil kurasi/filtering format Parquet & JSON
├── src/
│   └── utils.py                   # Pustaka fungsi bersama (astrometri, likelihood, Poisson, scrambling)
├── notebooks/
│   ├── README.md                  # Dokumentasi teknis, pseudocode & spesifikasi input-output notebook
│   ├── 00_test_environment.ipynb  # Uji stabilitas kernel & modul
│   ├── ...                        # Notebook analisis berurutan
│   └── D1_01_icecat_audit.ipynb   # Modul pendamping katalog alert ICECAT-1
├── results/
│   ├── figures/                   # Gambar ilmiah resolusi tinggi format PDF vektor
│   └── tables/                    # Tabel parameter numerik format JSON & LaTeX
├── logs/
│   ├── rencana_analisis.md        # Dokumen pra-registrasi keputusan analisis (FROZEN)
│   ├── data_quality_log.md        # Catatan audit integritas data mentah (G0 & G1)
│   ├── checksum_data_mentah.txt   # Checksum SHA-256 berkas data mentah
│   └── log_kerja.md               # Catatan rapat, presensi & pembagian tugas mingguan
└── report/
    ├── laporan.tex                # Berkas naskah laporan tunggal (Sampul UNAIR + Artikel 6-8 hal)
    ├── laporan.pdf                # Hasil kompilasi laporan akhir
    └── logo-unair.png             # Logo resmi Universitas Airlangga
```

---

## 📚 Dataset Primer & Referensi Ilmiah Terkait

1. **Katalog Alert ICECAT-1 (Sub-Jalur D1):**
   * *IceCube Event Catalog of Alert Tracks (ICECAT-1)*, mencakup 348 alert Gold & Bronze tracks.
   * Dataset Harvard Dataverse: [DOI: 10.7910/DVN/SCRUCD](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/SCRUCD).
2. **Data Arsip Titik Sumber TXS 0506+056 (Sub-Jalur D2):**
   * IceCube Collaboration, *"Neutrino emission from the direction of the blazar TXS 0506+056 prior to the 2017 alert"*, **Science 361, 147–151 (2018)**. [DOI: 10.1126/science.aat2890](https://www.science.org/doi/10.1126/science.aat2890).
   * Dataset 9,5 tahun (2008–2017): 6 musim pengamatan (`events_IC40.txt` s.d. `events_IC86c.txt`).
3. **Katalog Sumber Sinar Gamma Pembanding (Cross-Match D1):**
   * *Fermi-LAT Fourth Source Catalog, Data Release 4 (4FGL-DR4)*, Fermi Science Support Center / HEASARC: [Katalog VizieR J/ApJS/247/33](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/247/33).
