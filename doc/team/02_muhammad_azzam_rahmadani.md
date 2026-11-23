# 📊 Panduan Spesialisasi & Rencana Kerja: Muhammad Azzam Rahmadani
### Analis Data Primer ICECAT-1 & Spesialis Astrometri
**NIM:** 182221041 | **Peran Resmi:** Analis Data Primer Kelompok D3  
**Fokus Spesialisasi:** Audit Kualitas Data Mentah (G0/G1), Ekstraksi ICECAT-1, Transformasi Koordinat Bola (Ekuatorial ke Galaktik), dan Pembuatan 4 Grafik Distribusi Wajib serta Peta Langit Mollweide.

---

## 🎯 1. Tanggung Jawab Notebook Utama
Anda bertanggung jawab penuh atas fondasi data proyek pada:
1. [`notebooks/01_akuisisi_audit_data.ipynb`](../../notebooks/01_akuisisi_audit_data.ipynb) — Audit integritas kriptografis & fisis 348 alert ICECAT-1.
2. [`notebooks/02_transformasi_visualisasi.ipynb`](../../notebooks/02_transformasi_visualisasi.ipynb) — Transformasi koordinat galaktik dan perenderan 4 grafik distribusi wajib serta peta Mollweide.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Audit Data ICECAT-1 & Peta Sebaran (Gerbang G0 & G1)
- [x] Mencatat dan memverifikasi checksum SHA-256 berkas mentah pada [`logs/checksum_data_mentah.txt`](../../logs/checksum_data_mentah.txt).
- [ ] Menjalankan `notebooks/01_akuisisi_audit_data.ipynb`:
  - Memverifikasi rentang fisis: $\alpha \in [0^\circ, 360^\circ)$, $\delta \in [-90^\circ, +90^\circ]$, $r_{90} > 0^\circ$, $\text{MJD} \in [55694, 59578]$.
  - Memisahkan populasi alert kategori *Gold* ($S \ge 0{,}5$) dan *Bronze* ($0{,}3 \le S < 0{,}5$).
  - Mengekspor data bersih teroptimasi ke `data/processed/icecat_clean.parquet`.
- [ ] Menjalankan `notebooks/02_transformasi_visualisasi.ipynb`:
  - Mengonversi koordinat ekuatorial $(\alpha, \delta)$ ke koordinat galaktik $(l, b)$ menggunakan Astropy `SkyCoord`.
  - Memproduksi 4 grafik distribusi wajib:
    - `results/figures/fig01_distribusi_energi.pdf`
    - `results/figures/fig02_distribusi_signalness.pdf`
    - `results/figures/fig03_luas_daerah_kesalahan.pdf`
    - `results/figures/fig04_distribusi_lintang_galaktik.pdf`
  - Memproduksi peta bola langit proyeksi Mollweide: `results/figures/fig00_peta_langit_mollweide.pdf`.
- [ ] Memperbarui log audit kualitas data pada [`logs/data_quality_log.md`](../../logs/data_quality_log.md).

### 📅 MINGGU 2: Integrasi & Validasi Koordinat dengan Katalog Gamma (Gerbang G2)
- [ ] Bersama Salman, memastikan sistem koordinat antara ICECAT-1 dan Fermi 4FGL-DR4 berada pada epok standar yang sama (ICRS / J2000).
- [ ] Membantu Adrian menguji fungsi kalkulasi pemisahan sudut geosentris $\psi_{ij}$.
- [ ] Menulis draf **Bab 2 (Data dan Prosedur Audit)** pada `sections/02_data.tex`.

### 📅 MINGGU 3: Audit Visual & Finalisasi Grafik Laporan (Gerbang G3)
- [ ] Memastikan seluruh gambar grafik memenuhi standar publikasi: label sumbu lengkap dengan satuan fisis, ukuran font proporsional, dan resolusi vektor tajam (PDF/PNG 300 DPI).
- [ ] Menguji ulang seluruk sel Notebook 01 & 02 via *Restart & Run All*.

### 📅 MINGGU 4: Replikasi Silang & Penyusunan Lampiran (Gerbang G4)
- [ ] Memverifikasi kode akuisisi data tim replikasi Kelompok D1.
- [ ] Menyusun draf Lampiran A (Ringkasan Data-Quality Log) pada naskah laporan akhir.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Astrometri & Karakteristik Alert ICECAT-1"]:::main --> B["Aliran Alert Real-Time IceCube\n- Gold: Signalness >= 50%\n- Bronze: Signalness 30-50%"]:::sub
    A --> C["Transformasi Koordinat Langit\n- Ekuatorial (RA, Dec) J2000\n- Galaktik (l, b)\n- Proyeksi Mollweide Isotropik"]:::sub
    
    B --> D["Analisis Luas Daerah Kesalahan\n- Resolusi Sudut Rekonstruksi r90\n- Luas Sudut Padat Omega = pi * r90^2\n- Efek Luas Sudut pada Match Kebetulan"]:::main
    C --> D

    D --> E["Sintesis Data Bersih G0/G1\n- Ekspor Parquet Berindeks Cepat\n- Penjaminan Ketiadaan NaN/Data Anomali"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Apa perbedaan fisis dan teknis antara alert kategori Gold dan Bronze pada katalog ICECAT-1?**
   * *Jawaban:* Perbedaan terletak pada ambang batas nilai *signalness*. Kategori *Gold* memiliki *signalness* $\ge 0{,}50$ (probabilitas $\ge 50\%$ berasal dari fluks astrofisika difus), sedangkan *Bronze* memiliki *signalness* rata-rata $0{,}30 \le S < 0{,}50$. Kategori *Gold* diprioritaskan untuk penyiaran cepat multi-messenger ke observatorium dunia.
2. **Mengapa distribusi sinus lintang galaktik $\sin(b)$ seragam menunjukkan asal-usul ekstragalaktik?**
   * *Jawaban:* Luas elemen diferensial bola langit adalah $d\Omega = d\alpha d(\sin b)$. Jika sumber terdistribusi secara isotropik di seluruh alam semesta (ekstragalaktik), jumlah event per satuan $\sin(b)$ akan berupa garis datar konstan. Jika sumber berasal dari galaksi kita sendiri (Bima Sakti), akan terjadi penumpukan tajam di sekitar bidang galaktik ($b \approx 0^\circ$).
3. **Mengapa penanganan daerah kesalahan sudut sebagai lingkaran sederhana ($r_{90}$) memiliki keterbatasan dibanding elips kontur aslinya?**
   * *Jawaban:* Rekonstruksi arah lintasan muon di detektor es sebenarnya memiliki ketidakpastian yang asimetris karena geometri string kabel IceCube yang heksagonal. Mengasumsikan kontur lingkaran dapat sedikit menaksir berlebih (*overestimate*) atau menaksir kurang (*underestimate*) luas pencarian di arah-arah sudut tertentu.
