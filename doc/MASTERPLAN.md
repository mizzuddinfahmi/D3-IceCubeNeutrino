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
| **Muhammad Salman Salim Barabud**<br>`182231057` | Penjamin Mutu (QA) | Astrofisika Gamma & QA | • Kurasi katalog ekstragalaktik Fermi 4FGL-DR4 via VizieR<br>• Analisis lanjutan berbobot *signalness* [L] & *flux-cuts*<br>• Validasi kuantitatif vs rilis resmi ApJS 2023<br>• Penanggung jawab **Notebook 03, 06, & 07** |

---

## 📅 Roadmap Pelaksanaan Mingguan (Gerbang Mutu G0 s.d. G4)

### 🔹 MINGGU 1: Gerbang G0 & G1 (Audit Data & Pra-Registrasi)
- [x] G0: Checksum SHA-256 data mentah terverifikasi (`logs/checksum_data_mentah.txt`).
- [x] G1: Pembekuan dokumen pra-registrasi sebelum *unblinding* (`logs/rencana_analisis.md`).
- [ ] Eksekusi Notebook 01: pembersihan data dan ekspor `data/processed/icecat_clean.parquet`.
- [ ] Eksekusi Notebook 02: menghasilkan 4 gambar distribusi wajib dan peta Mollweide di `results/figures/`.

### 🔹 MINGGU 2: Gerbang G2 (Kurasi Katalog & Cross-Match Spasial)
- [ ] Eksekusi Notebook 03: kurasi katalog Fermi-LAT 4FGL-DR4 blazar sample via VizieR.
- [ ] Eksekusi Notebook 04: pencocokan spasial alert vs blazar dan penentuan $N_{\text{cocok}}^{\text{obs}}$.
- [ ] G2: Verifikasi algoritma pencocokan pada data sintetik untuk membuktikan ketiadaan bias tepi.

### 🔹 MINGGU 3: Gerbang G3 (Simulasi Monte Carlo & Pembekuan Kode)
- [ ] Eksekusi Notebook 05: simulasi RA Scrambling $M \ge 1.000$ iterasi, histogram null vs teramati, dan $p$-value empiris.
- [ ] Eksekusi Notebook 06: analisis lanjutan berbobot *signalness* [L] dan tabel validasi.
- [ ] Eksekusi Notebook 07: sintesis astrofisika multi-messenger dan jawaban pertanyaan wajib.
- [ ] G3: *Code Freeze* v1.0 — seluruh 7 notebook dapat dijalankan ulang dari sel awal sampai akhir secara otomatis.

### 🔹 MINGGU 4: Gerbang G4 (Replikasi Silang & Simposium)
- [ ] G4: Pertukaran repositori dengan **Kelompok D1** untuk uji replikasi silang independen.
- [ ] Pengisian Formulir Laporan Replikasi resmi (Lampiran E).
- [ ] Kompilasi final `doc/report/laporan.pdf` (6–8 halaman isi).
- [ ] Pembuatan Poster Ilmiah A1 potret untuk mini-simposium kelas.
