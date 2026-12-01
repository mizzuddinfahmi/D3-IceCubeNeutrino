# 📦 Paket Replikasi Resmi — Kelompok D3 (Jalur D1)
### Proyek Akhir Fisika Partikel: Analisis Data Neutrino IceCube (Nobel Fisika 2026)
**Status Pembekuan:** `Code Freeze v1.0` | **Tanggal Pembekuan:** 30 November 2026  
**Kelompok Pengembang:** D3 | **Kelompok Replikator Mitra:** Kelompok D1 (Sesuai Panduan Bab 12.2)  
**Penjamin Mutu (QA):** Wanda Aisyah (`182231021`) | **Koordinator:** Muhammad Izzuddin Fahmi (`182221011`)

---

## 1. Spesifikasi Lingkungan & Dependensi (`Bab 12.2 #2`)
* **Versi Python Terverifikasi:** `Python 3.12.3` (memenuhi syarat minimal $\ge 3.10$).
* **Pustaka Utama (`requirements.txt`):**
  `numpy==2.5.4`, `scipy==1.18.1`, `pandas==3.1.1`, `astropy==8.0.2`, `matplotlib==3.11.2`, `pyarrow==26.0.1`.
* **Instruksi Persiapan Lingkungan Bersih:**
  ```bash
  git clone git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git
  cd D3-IceCubeNeutrino
  python -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  ```

---

## 2. Lokasi Data Mentah & Checksum SHA-256 (`Bab 12.2 #3`)
Seluruh berkas data mentah berada dalam status *read-only* di folder `data/raw/`. Jalankan `sha256sum -c logs/checksum_data_mentah.txt` dari akar proyek untuk memverifikasi keutuhan berkas:

| Berkas Data Mentah | Ukuran / Isi | SHA-256 |
|---|---|---|
| `data/raw/icecat_1/IceCube_Gold_Bronze_Tracks.csv` | 349 baris (348 alert) | `7d5013db3f210004b58414badcac739fc4bf6f90c5b5a495347f8a9080767e15` |
| `data/raw/icecat_1/a_README` | Dokumentasi rilis ICECAT-1 | `3f2bab839c1698031dc99f8eeee47b2f7f820c9763a5ba889102191c43a9b49b` |
| `data/raw/fermi_4fgl/fermilpsc_heasarc.vot.xml` | 7.195 sumber 4FGL-DR4 | `d6fd9df861a0d47057c770fffa3a19f7e84039e206a444f8554dde234a2d6186` |

*(Catatan: apabila `fermilpsc_heasarc.vot.xml` belum tersedia di mesin replikator, Notebook 03 secara otomatis mengunduhnya dari server resmi NASA HEASARC TAP).*

---

## 3. Urutan Eksekusi Notebook & Perkiraan Waktu (`Bab 12.2 #1`)
Seluruh *notebook* memakai **jalur relatif terhadap akar proyek** dan **`SEED = 42`** secara konsisten tanpa intervensi manual (*Restart & Run All*):

1. `notebooks/00_test_environment.ipynb` (~2 detik)
2. `notebooks/01_akuisisi_audit_data.ipynb` (~3 detik) $\to$ menghasilkan `data/processed/icecat_clean.parquet`
3. `notebooks/02_transformasi_visualisasi.ipynb` (~4 detik) $\to$ menghasilkan `fig00`–`fig04b` & `icecat_transformed.parquet`
4. `notebooks/03_estimasi_latar.ipynb` (~3 detik) $\to$ menghasilkan `data/processed/fermi_4fgl_curated.parquet` & `fig04c`–`fig04d`
5. `notebooks/04_inferensi_statistik.ipynb` (~8 detik) $\to$ menghasilkan `data/processed/matches_observed.json` & `fig04e`
6. `notebooks/05_ketidakpastian.ipynb` (~25 detik) $\to$ $M = 10.000$ iterasi, menghasilkan `results/tables/hasil_d1_crossmatch.json` & `fig05`
7. `notebooks/06_validasi.ipynb` (~55 detik) $\to$ Analisis `[L]`, tabel validasi 6 kolom, `hasil_validasi_d1.json` & `fig06`
8. `notebooks/07_interpretasi_fisika.ipynb` (~3 detik) $\to$ `results/tables/ringkasan_interpretasi_dan_kunci.json`

---

## 4. Daftar 8 Angka Kunci & Toleransi Pencocokan (`Bab 12.2 #4` & `Bab 12.4`)
Sumber otomatis: [`results/tables/ringkasan_interpretasi_dan_kunci.json`](../results/tables/ringkasan_interpretasi_dan_kunci.json).

| ID | Kuantitas Kunci | Nilai Laporan | Toleransi Replikasi | Berkas & Notebook Asal |
|:--:|---|:---:|---|---|
| 1 | Jumlah total alert ICECAT-1 bersih | **`348`** | `0` (eksak) | NB 01 / `ringkasan_audit_icecat.json` |
| 2 | Median energi neutrino ICECAT-1 [TeV] | **`151,5`** | $\pm 10^{-6}\text{ TeV}$ | NB 01 / `ringkasan_audit_icecat.json` |
| 3 | Median luas kotak galat 90% [$\text{deg}^2$] | **`7,7091`** | $\pm 10^{-4}\text{ deg}^2$ | NB 01 / `ringkasan_audit_icecat.json` |
| 4 | Jumlah blazar kurasi 4FGL-DR4 (`bll`/`fsrq`/`bcu`) | **`3933`** | `0` (eksak) | NB 03 / `ringkasan_katalog_4fgl.json` |
| 5 | Jumlah alert cocok teramati ($N_{\text{cocok}}^{\text{obs}}$) | **`160`** | `0` (eksak) | NB 04 & 05 / `hasil_d1_crossmatch.json` |
| 6 | Rata-rata null *RA Scrambling* ($M=10.000$) | **`170,4572`** | Eksak (`SEED=42`); atau $\pm 0{,}22$ (seed bebas) | NB 05 / `hasil_d1_crossmatch.json` |
| 7 | Nilai $p$-value empiris uji primer ($M=10.000$) | **`0,9351`** | Eksak (`SEED=42`); atau $\pm 0{,}0025$ ($\sigma_p$) | NB 05 / `hasil_d1_crossmatch.json` |
| 8 | Pergeseran $N_{\text{cocok}}$ (Kotak CSV $\to$ Lingkaran $r_{90}$) | **`13`** | `0` (eksak) | NB 06 / `hasil_validasi_d1.json` |

---

## 5. Draf Laporan & Poster untuk Ditelaah (`Bab 12.2 #5`)
* **Draf Laporan Lengkap (8 halaman isi + Sampul + Lampiran):** [`doc/report/laporan.pdf`](report/laporan.pdf)
* **Draf Poster Ilmiah A1 Potret (594 × 841 mm):** [`doc/report/poster_d3_jalur_d1.pdf`](report/poster_d3_jalur_d1.pdf)
* **Templat Laporan Replikasi (untuk diisi Kelompok D1):** Panduan Proyek Lampiran E.
