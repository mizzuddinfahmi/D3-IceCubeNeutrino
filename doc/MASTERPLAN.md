# 🛠️ MASTERPLAN EKSEKUSI & TRACKER OPERASIONAL JALUR D1
### Proyek Analisis Data Neutrino IceCube (UAS Fisika Partikel)
**Kelompok:** D3 | **Sub-Jalur Resmi:** D1 (Katalog Alert ICECAT-1 & Cross-Match Sumber Astrofisika)  
**Format Laporan Akhir:** LaTeX Modular ([`doc/report/laporan.tex`](report/laporan.tex) $\to$ [`doc/report/laporan.pdf`](report/laporan.pdf)) | A4 | TNR 12 | Spasi 1.5  

---

## 📌 Peta Keterhubungan Arsitektur: Pipeline $\to$ Output $\to$ Bab Laporan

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

## 👥 Roster Tim & Alokasi Spesialisasi (Fokus Penuh Jalur D1)

| Anggota & NIM | Peran Resmi Panduan | Spesialisasi Teknis D1 | Fokus Tanggung Jawab Utama |
|---|---|---|---|
| **Muhammad Izzuddin Fahmi**<br>`182221011` | Koordinator Kelompok | Integrasi Sistem & Replikasi | • Pra-registrasi resmi ([`logs/rencana_analisis.md`](../logs/rencana_analisis.md))<br>• Manajemen repositori Git & PR review<br>• Integrasi naskah laporan LaTeX modular<br>• **Replikasi Silang dengan Kelompok D1 (Gerbang G4)** |
| **Muhammad Azzam Rahmadani**<br>`182221041` | Analis Data Primer | Akuisisi ICECAT-1 & Astrometri | • Audit kualitas data mentah (G0/G1)<br>• Transformasi koordinat bola ekuatorial $\to$ galaktik<br>• Pembuatan 4 grafik distribusi wajib & peta Mollweide<br>• Penanggung jawab **Notebook 01 & 02** |
| **Mochammad Adriansyah Al Rizki**<br>`182231047` | Analis Statistik | Komputasi Monte Carlo | • Formulasi jarak sudut geosentris $\psi_{ij} \le r_{90}$<br>• Simulasi RA Scrambling ($M \ge 1.000$ hingga $10.000$)<br>• Konstruksi kurva distribusi null & $p$-value empiris<br>• Penanggung jawab **Notebook 04 & 05** |
| **Muhammad Salman Salim Barabud**<br>`182231057` | Analis Fisika | Astrofisika Gamma & Multi-Messenger | • Kurasi katalog ekstragalaktik Fermi 4FGL-DR4 via VizieR<br>• Pemodelan fotohadronik ($p\gamma$) & sintesis fisika<br>• Perumusan jawaban pertanyaan wajib D1 & Bab 9.1<br>• Penanggung jawab **Notebook 03 & 07** |
| **Wanda Aisyah**<br>`182231021` | Penjamin Mutu (QA) | Audit Mutu & Validasi Replikasi | • Audit ketertelusuran angka laporan (*traceability audit*)<br>• Validasi kuantitatif vs rilis resmi ApJS 2023 (Tabel validasi)<br>• Analisis lanjutan berbobot *signalness* [L] & *flux-cuts*<br>• Pengujian *cross-machine* & paket replikasi (**Notebook 06**) |

---

## 📅 Roadmap Pelaksanaan Mingguan: Pasangan Tonggak (Milestones) & Gerbang Mutu (Gates)

Dalam metodologi resmi panduan (Bab 4), setiap pekan memiliki **Tonggak (M)** berupa produk nyata yang harus diserahkan (*deliverables*), dan **Gerbang (G)** berupa kriteria pengujian mutu (*quality criteria* Go / No-Go).

```mermaid
flowchart LR
    classDef stage fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef mg fill:#1b5e20,stroke:#81c784,stroke-width:2px,color:#ffffff;

    W1["Minggu 1: Fondasi & Audit"]:::stage --> MG1["Tonggak M1 & Gerbang G0/G1"]:::mg
    MG1 --> W2["Minggu 2: Model & Pipeline"]:::stage
    W2 --> MG2["Tonggak M2 & Gerbang G2"]:::mg
    MG2 --> W3["Minggu 3: Analisis & Validasi"]:::stage
    W3 --> MG3["Tonggak M3 & Gerbang G3"]:::mg
    MG3 --> W4["Minggu 4: Replikasi & Simposium"]:::stage
    W4 --> MG4["Tonggak M4 & Gerbang G4"]:::mg
```

---

### 🔹 MINGGU 1: Fondasi Data, Audit, dan Pra-Registrasi
#### 🎯 Tonggak M1 (Deliverables Akhir Minggu 1):
- [x] **M1.1:** Rencana analisis pra-registrasi resmi terkunci di [`logs/rencana_analisis.md`](../logs/rencana_analisis.md).
- [x] **M1.2:** Data-quality log versi 1 didokumentasikan di [`logs/data_quality_log.md`](../logs/data_quality_log.md).
- [x] **M1.3:** Empat grafik distribusi wajib dan peta langit awal di `results/figures/`:
  - `fig01_distribusi_energi.pdf`
  - `fig02_distribusi_signalness.pdf`
  - `fig03_luas_daerah_kesalahan.pdf`
  - `fig04_distribusi_lintang_galaktik.pdf`
  - `fig00_peta_langit_mollweide.pdf` (serta `fig04b_distribusi_ra_dec.pdf`)
- [x] **M1.4:** Catatan verifikasi Gerbang G0 selesai diisi.

#### 🛡️ Gerbang Mutu G0 & G1:
- [x] **Gerbang G0 (Data Cukup):**
  - [x] Berkas data `IceCube_Gold_Bronze_Tracks.csv` dapat dibuka dan dibaca.
  - [x] Variabel posisi ($\alpha, \delta$), energi ($\log_{10}E$), galat sudut ($r_{90}$), dan signalness tersedia lengkap.
  - [x] Checksum SHA-256 terverifikasi di [`logs/checksum_data_mentah.txt`](../logs/checksum_data_mentah.txt).
  - [x] Batasan penggunaan data publik (ketiadaan waktu mikrodetik dan respons diskret) dipahami.
- [x] **Gerbang G1 (Siap Masuk ke Model):**
  - [x] Data quality log mencatat 348 baris, ketiadaan NaN/duplikat, dan rentang fisis valid.
  - [x] Nilai fisis masuk akal ($\alpha \in [0^\circ, 360^\circ)$, $\delta \in [-90^\circ, +90^\circ]$).
  - [x] Tingkat analisis minimum (cross-match haversine & RA scrambling $M \ge 1.000$) disebut dengan jelas.

---

### 🔹 MINGGU 2: Kurasi Katalog, Cross-Match, & Pipeline End-to-End
#### 🎯 Tonggak M2 (Deliverables Akhir Minggu 2):
- [x] **M2.1:** Pipeline tingkat minimum berjalan end-to-end dari data mentah sampai menghasilkan angka kecocokan pertama $N_{\text{cocok}}^{\text{obs}} = 160 / 348$ di `data/processed/matches_observed.json` & `results/tables/hasil_m2_crossmatch_awal.json`.
- [x] **M2.2:** Draf naskah laporan bagian **Data** (Bab 2) dan **Metode** (Bab 3) selesai (> 2 halaman) di `doc/report/sections/`.

#### 🛡️ Gerbang Mutu G2 (Model Dapat Dipercaya):
- [x] Uji *Null Test*: Pada data acak tanpa sinyal (200 realisasi), nilai rata-rata $\langle N_{\text{cocok}}^{\text{null}} \rangle = 170{,}31 \pm 7{,}10$ konsisten dengan prediksi Poisson analitik ($174{,}78$); uji `compute_TS` isotropik memberi fraksi $\text{TS}=0$ sebesar $0{,}57$.
- [x] Seluruh notebook dari 00 sampai 04 dapat dijalankan berurutan tanpa intervensi manual.
- [x] Seed acak generator (`SEED = 42`) dan versi dependensi tercatat konsisten.
- [x] Satu angka kunci ($N_{\text{cocok}}^{\text{obs}} = 160$) dihitung dengan dua cara independen (vektorisasi NumPy vs `Astropy SkyCoord`) dan hitung manual IC170922A--TXS 0506+056 ($\psi = 0{,}1131^\circ$), hasilnya cocok persis.

---

### 🔹 MINGGU 3: Simulasi Monte Carlo Penuh, Validasi, & Pembekuan Kode
#### 🎯 Tonggak M3 (Deliverables Akhir Minggu 3):
- [x] **M3.1:** Seluruh notebook analisis (NB 00 s.d. NB 07) dibekukan dengan label **Code Freeze v1.0** (30 Nov 2026).
- [x] **M3.2:** Draf laporan lengkap mencakup seluruh bagian (Bab 1 s.d. Bab 7 tepat 6–8 halaman isi, serta Pustaka dan Lampiran) terkompilasi di `doc/report/laporan.pdf`.
- [x] **M3.3:** Draf Poster Ilmiah ukuran A1 Potret (594 × 841 mm) untuk mini-simposium selesai dikompilasi di `doc/report/poster_d3_jalur_d1.pdf`.
- [x] **M3.4:** Paket replikasi siap diserahkan kepada **Kelompok D1** melalui `doc/PAKET_REPLIKASI_D1.md` (instruksi `requirements.txt`, 8 angka kunci & toleransi, checksum SHA-256).

#### 🛡️ Gerbang Mutu G3 (Siap Direplikasi):
- [x] Seluruh notebook (00 s.d. 07) diuji *Restart & Run All* dari awal sampai akhir tanpa jalur absolut maupun intervensi manual (di mesin lokal; uji *cross-machine* pada laptop anggota lain belum dijalankan).
- [x] Setiap angka di draf laporan terlacak 100% ke berkas JSON di `results/tables/` (*traceability audit*).
- [x] Validasi terhadap benchmark publikasi resmi (ICECAT-1 ApJS 2023) selesai pada `results/tables/tabel_validasi.tex` (irisan 2011–2020 cocok tepat 275 alert; selisih +73 dijelaskan).
- [x] Seluruh pertanyaan wajib panduan (Bab 9.1 dengan bukti numerik pergeseran 13 alert / 7,51%, serta 3 pertanyaan wajib Jalur D1) terjawab lengkap di Bab 5 & Bab 6 laporan.

---

### 🔹 MINGGU 4: Replikasi Silang Kelompok D1, Laporan Akhir, & Mini-Simposium
#### 🎯 Tonggak M4 (Deliverables Akhir Minggu 4 / H+1 Simposium):
- [ ] **M4.1:** Seluruh masukan dan temuan dari kelompok replikator (Kelompok D1) ditanggapi dan diperbaiki.
- [ ] **M4.2:** Naskah Laporan Akhir resmi memenuhi 100% daftar periksa Lampiran G (ketat 6–8 halaman isi).
- [ ] **M4.3:** Notebook akhir dibekukan ulang dengan label versi **v1.1 / final**.
- [ ] **M4.4:** Seluruh 5 anggota tim mengisi formulir refleksi individu dan lembar penilaian sejawat (*peer review*).
- [ ] **M4.5:** Pengumpulan paket lengkap proyek (repositori, laporan PDF, log kerja akumulasi, dan poster) paling lambat H+1 simposium.

#### 🛡️ Gerbang Mutu G4 (Pengumpulan Akhir & Replikasi Terverifikasi):
- [ ] Uji replikasi silang atas repositori Kelompok D1 selesai dijalankan, dan **Formulir Laporan Replikasi resmi (Lampiran E Panduan)** ditandatangani kedua koordinator.
- [ ] Nilai signifikansi $p$-value empiris akhir terbukti tahan uji (*robust*) terhadap variasi teknis.
- [ ] Berkas cetak laporan PDF siap dikumpulkan ke Departemen Fisika UNAIR.
