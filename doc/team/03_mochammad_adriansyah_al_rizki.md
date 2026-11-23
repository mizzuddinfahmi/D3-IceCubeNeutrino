# 🎲 Panduan Spesialisasi & Rencana Kerja: Mochammad Adriansyah Al Rizki
### Analis Statistik & Komputasi Monte Carlo Scrambling
**NIM:** 182231047 | **Peran Resmi:** Analis Statistik Kelompok D3  
**Fokus Spesialisasi:** Algoritma Cross-Match Spasial, Simulasi Monte Carlo Pengacakan Asensio Rekta (RA Scrambling $M \ge 1.000$), Distribusi Null Hipotesis Kebetulan, dan Perhitungan Nilai $p$-value Empiris.

---

## 🎯 1. Tanggung Jawab Notebook Utama
Anda memegang kendali atas jantung inferensi statistik pada:
1. [`notebooks/04_inferensi_statistik.ipynb`](../../notebooks/04_inferensi_statistik.ipynb) — Algoritma *cross-match* spasial dan penghitungan nilai teramati $N_{\text{cocok}}^{\text{obs}}$.
2. [`notebooks/05_ketidakpastian.ipynb`](../../notebooks/05_ketidakpastian.ipynb) — Simulasi Monte Carlo RA Scrambling ($M \ge 1.000$) dan kurva distribusi null.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Perancangan Algoritma Geosentris & Uji Skalabilitas
- [ ] Merancang fungsi vektorisasi pemisahan sudut $\psi_{ij}$ berbasis NumPy untuk memproses 348 alert terhadap ribuan sumber 4FGL secara cepat ($< 1$ detik).
- [ ] Memverifikasi kepatuhan terhadap dokumen pra-registrasi: menerapkan kebijakan *unique matched alert*.

### 📅 MINGGU 2: Eksekusi Cross-Match Nyata & Null Test Sintetik (Gerbang G2)
- [ ] Menjalankan `notebooks/04_inferensi_statistik.ipynb`:
  - Menghitung nilai teramati $N_{\text{cocok}}^{\text{obs}}$.
  - Menyimpan data asosiasi ke `data/processed/matches_observed.json`.
- [ ] Melakukan uji coba pengacakan RA awal ($M = 100$ iterasi) untuk memastikan kode bebas galat memori.
- [ ] Menulis draf **Bab 3 (Metode Analisis)** pada `sections/03_metode.tex`.

### 📅 MINGGU 3: Simulasi Monte Carlo Penuh & Penentuan Signifikansi (Gerbang G3)
- [ ] Menjalankan `notebooks/05_ketidakpastian.ipynb`:
  - Mengeksekusi pengacakan Asensio Rekta penuh sebanyak $M = 1.000$ iterasi (dan uji konvergensi hingga $M = 10.000$).
  - Mempertahankan nilai Deklinasi ($\delta$) dan ukuran kontur kesalahan ($r_{90}$) pada setiap alert.
  - Membangun distribusi frekuensi $N_{\text{cocok}}^{\text{null}}$.
  - Menghitung nilai ekspektasi acak $\langle N_{\text{cocok}}^{\text{null}} \rangle$, deviasi standar $\sigma_{\text{null}}$, dan $p$-value empiris.
  - Memproduksi histogram `results/figures/fig05_histogram_scrambling.pdf` dengan garis penanda nilai teramati.
  - Mengekspor hasil numerik ke `results/tables/hasil_d1_crossmatch.json`.
- [ ] Menulis draf **Bab 4 (Hasil dan Pembahasan Numerik)** pada `sections/04_hasil.tex`.

### 📅 MINGGU 4: Replikasi Silang & Finalisasi Statistik (Gerbang G4)
- [ ] Memverifikasi kalkulasi statistik dan simulasi scrambling Kelompok D1 untuk mendeteksi potensi divergensi numerik.
- [ ] Menguji ketahanan angka statistik (*traceability check*) terhadap naskah laporan akhir.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Metodologi Inferensi Statistik Jalur D1"]:::main --> B["Formulasi Cross-Match Teramati\n- Pemisahan Sudut geosentris\n- Kriteria Pencocokan psi <= r90\n- Kebijakan Unique Matched Alert"]:::sub
    A --> C["Simulasi Monte Carlo RA Scrambling\n- Randomisasi Seragam RA in [0, 360)\n- Konservasi Deklinasi & Acceptance Detektor\n- M >= 1000 Iterasi"]:::sub
    
    B --> D["Evaluasi Hipotesis Null (H0)\n- Konstruksi Distribusi Frekuensi N_null\n- Ekspektasi Kebetulan Murni\n- Perhitungan p-value Empiris"]:::main
    C --> D

    D --> E["Koreksi Trial Factor & Robustness\n- Pengujian Stabilitas M=1000 vs M=10000\n- Pelaporan Signifikansi Bebas Bias"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa pada pengacakan alert, Asensio Rekta (RA) boleh diacak secara seragam tetapi Deklinasi ($\delta$) wajib dipertahankan?**
   * *Jawaban:* Detektor IceCube terletak persis di Kutub Selatan geografis. Akibat rotasi Bumi pada porosnya, sensitivitas penerimaan detektor bersifat simetris terhadap RA (seluruh RA disapu seragam selama 24 jam). Namun, sensitivitas detektor sangat bergantung pada deklinasi $\delta$ (sudut zenit) karena pengaruh ketebalan materi Bumi yang dilewati neutrino. Mengacak deklinasi akan merusak fungsi penerimaan (*acceptance*) detektor dan membiaskan distribusi null latar belakang.
2. **Bagaimana cara menghitung nilai $p$-value empiris dari simulasi Monte Carlo pengacakan RA?**
   * *Jawaban:* Nilai $p$-value empiris dihitung sebagai fraksi iterasi scrambling di mana jumlah kecocokan acak $N_{\text{cocok}}^{(m)}$ sama dengan atau lebih besar dari nilai yang diamati pada data asli ($N_{\text{cocok}}^{\text{obs}}$):
     $$p = \frac{1}{M} \sum_{m=1}^{M} \mathbb{I}\left(N_{\text{cocok}}^{(m)} \ge N_{\text{cocok}}^{\text{obs}}\right)$$
3. **Berapa jumlah iterasi minimum pengacakan RA yang dibutuhkan untuk mengklaim signifikansi statistik?**
   * *Jawaban:* Panduan Bab 9.5 D1 mewajibkan $M \ge 1.000$ iterasi. Dengan $M = 1.000$, resolusi $p$-value terkecil yang dapat diukur adalah $1/1000 = 0{,}001$ ($\approx 3\sigma$). Jika tidak ada satu pun hasil acak yang melebihi teramati, kita hanya dapat melaporkan batas atas $p < 0{,}001$ dan perlu menaikkan iterasi hingga $M = 10.000$ untuk menguji signifikansi lebih tinggi.
