# Proyek IceCube — Analisis Data Neutrino

**Mata Kuliah:** Fisika Partikel  
**Tema:** Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Kelompok:** Kelompok D — Jalur D (Alert Real-Time dan Analisis Domain Waktu: ICECAT-1 & TXS 0506+056)  
**Dosen Pengampu:** Andi Hamim Zaidan, S.Si., M.Sc., Ph.D.  

### Anggota Kelompok:
1. **Muhammad Izzuddin Fahmi** (182221011) — *Koordinator*
2. **Muhammad Azzam Rahmadani** (182221041) — *Analis Data*
3. **Mochammad Adriansyah Al Rizki** (182231047) — *Analis Statistik*
4. **Muhammad Salman Salim Barabud** (182231057) — *Analis Fisika / Penjamin Mutu*

---

## 🚀 Panduan Setup Lingkungan

### 1. Menjalankan Otomatis (Rekomendasi Linux/macOS)
Skrip otomatis sudah tersedia untuk membuat virtual environment, menginstal dependensi, dan mendaftarkan kernel Jupyter:
```bash
bash setup.sh
```

### 2. Menjalankan Manual
```bash
# Buat dan aktifkan virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

# Instalasi dependensi
pip install --upgrade pip
pip install -r requirements.txt

# Daftarkan kernel untuk VSCode / Jupyter
python -m ipykernel install --user --name icecube-uas --display-name "IceCube-UAS (Python 3.12)"
```

Di VSCode, buka notebook (`.ipynb`), klik **Select Kernel** di pojok kanan atas, lalu pilih **IceCube-UAS (Python 3.12)**.

---

## 📓 Struktur dan Alur Notebook

Jalankan notebook secara berurutan sesuai alur pipeline analisis (Bab 8 Panduan):

| No | Berkas Notebook | Deskripsi & Tujuan | Estimasi Waktu |
|:--:|---|---|:---:|
| 00 | [`notebooks/00_test_environment.ipynb`](notebooks/00_test_environment.ipynb) | Uji kelayakan environment, pustaka, dan modul `src/utils.py` | < 1 menit |
| 01 | [`notebooks/01_akuisisi_audit_data.ipynb`](notebooks/01_akuisisi_audit_data.ipynb) | Akuisisi data mentah, verifikasi checksum SHA-256, audit nilai fisis (G0 & G1) | ~5 menit |
| 02 | [`notebooks/02_transformasi_visualisasi.ipynb`](notebooks/02_transformasi_visualisasi.ipynb) | Transformasi koordinat (ekuator ke galaktik), 3 gambar utama M1 | ~5 menit |
| 03 | [`notebooks/03_estimasi_latar.ipynb`](notebooks/03_estimasi_latar.ipynb) | Estimasi latar belakang data-driven via RA scrambling & fungsi $B(\delta)$ | ~5 menit |
| 04 | [`notebooks/04_inferensi_statistik.ipynb`](notebooks/04_inferensi_statistik.ipynb) | Likelihood Poisson, optimasi $\hat{n}_s$, Test Statistic (TS), pseudo-experiment | ~15–30 menit |
| 05 | [`notebooks/05_ketidakpastian.ipynb`](notebooks/05_ketidakpastian.ipynb) | Profil likelihood ($1\sigma/68\%$, $90\%$), uji kepekaan binning/seleksi | ~5 menit |
| 06 | [`notebooks/06_validasi.ipynb`](notebooks/06_validasi.ipynb) | Benchmark kuantitatif terhadap publikasi resmi kolaborasi IceCube (G3) | ~5 menit |
| 07 | [`notebooks/07_interpretasi_fisika.ipynb`](notebooks/07_interpretasi_fisika.ipynb) | Diskusi fisis, jawaban pertanyaan wajib Bab 9.1 & jalur analisis | ~5 menit |

---

## 📁 Struktur Direktori Proyek

```text
uas/
├── README.md                      # Dokumentasi utama proyek
├── requirements.txt               # Versi pasti dependensi Python
├── setup.sh                       # Skrip bash inisialisasi lingkungan kerja
├── data/
│   ├── raw/                       # Data mentah IceCube (bersifat read-only, jangan diubah)
│   └── processed/                 # Data hasil kurasi/filtering untuk analisis
├── src/
│   └── utils.py                   # Modul pustaka kustom (koordinat, likelihood, scrambling, dsb.)
├── notebooks/                     # Kumpulan notebook berurutan (00 s.d. 07)
├── results/
│   ├── figures/                   # Gambar, grafik spektrum, dan peta langit keluaran kode
│   └── tables/                    # Tabel data numerik dan ringkasan angka kunci (JSON/CSV)
├── logs/
│   ├── data_quality_log.md        # Catatan audit integritas data mentah (G0/G1)
│   ├── log_kerja.md               # Presensi dan catatan rapat kelompok
│   └── rencana_analisis.md        # Dokumen perencanaan analisis jalur
└── report/
    ├── laporan.tex                # Berkas utama laporan (sudah menyatu: sampul + isi artikel A4 TNR 12)
    ├── laporan.pdf                # Hasil kompilasi laporan siap kumpul
    └── logo-unair.png             # Logo resmi Universitas Airlangga
```

---

## 🔗 Referensi Dataset & Publikasi Resmi IceCube

Berikut tautan dataset publik dan makalah ilmiah acuan berdasarkan jalur analisis:

### 1. Data Umum & Pencarian Sumber Titik (Jalur A & B)
- **Point-Source 10-Year (2008–2018):** [IceCube PS Data Release](https://icecube.wisc.edu/science/data/PS-IC40-IC86_VII) | [Dokumen Pendamping (arXiv:2101.09836)](https://arxiv.org/abs/2101.09836)
- **Dataverse Harvard (10-yr Data):** [DOI: 10.7910/DVN/MMIIZA](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/MMIIZA) | [DOI: 10.7910/DVN/VKL316](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/VKL316)
- **NGC 1068 Source Search:** [IceCube Release NGC 1068](https://icecube.wisc.edu/data-releases/2022/11/evidence-for-neutrino-emission-from-the-nearby-active-galaxy-ngc-1068/) | [Science Paper (2022)](https://www.science.org/stoken/author-tokens/ST-839/full) | [arXiv:2211.09972](https://arxiv.org/abs/2211.09972)

### 2. Fluks Neutrino Difus / HESE (Jalur C)
- **HESE 7.5 Tahun:** [Phys. Rev. D 104, 022002 (2021)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.104.022002) | [arXiv:2011.03545](https://arxiv.org/abs/2011.03545)
- **Dataverse HESE Data Release:** [DOI: 10.7910/DVN/PZNO2T](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/PZNO2T)

### 3. Multi-Messenger & Alert Domain Waktu (Jalur D)
- **TXS 0506+056 Blazar:** [Science 361, eaat2890 (2018)](https://www.science.org/doi/10.1126/science.aat2890)
- **Dataverse Alert Tracks:** [DOI: 10.7910/DVN/SCRUCD](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/SCRUCD)

### 4. Osilasi Neutrino Atmosfer & Resonansi Glashow (Jalur E)
- **Osilasi 3 Tahun (Atmospheric Neutrinos):** [IceCube Release 2018](https://icecube.wisc.edu/data-releases/2018/02/measurement-of-atmospheric-neutrino-oscillations-with-three-years-of-data-from-the-full-sky/) | [High-Statistics Samples 2019](https://icecube.wisc.edu/data-releases/2019/05/three-year-high-statistics-neutrino-oscillation-samples/) | [Data Release 2015](https://icecube.wisc.edu/data-releases/2015/01/icecube-oscillations-3-years-muon-neutrino-disappearance-data/)
- **Kandidat Resonansi Glashow ($\bar{\nu}_e + e^- \to W^-$ pada 6.3 PeV):** [Nature 591, 220–224 (2021)](https://www.nature.com/articles/s41586-021-03256-1) | [IceCube Data Release Glashow Candidate](https://icecube.wisc.edu/data-releases/2021/03/icecube-data-for-the-first-glashow-resonance-candidate/)
- **Portal Data Rilis IceCube:** [IceCube All Science Data Releases](https://icecube.wisc.edu/science/data-releases/)
