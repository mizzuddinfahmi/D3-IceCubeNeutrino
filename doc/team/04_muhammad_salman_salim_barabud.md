# 🔬 Panduan Spesialisasi & Rencana Kerja: Muhammad Salman Salim Barabud
### Analis Astrofisika, Katalog Gamma & Penjamin Mutu (QA)
**NIM:** 182231057 | **Peran Resmi:** Analis Astrofisika & Penjamin Mutu Kelompok D3  
**Fokus Spesialisasi:** Kurasi Katalog Fermi-LAT 4FGL, Analisis Lanjutan Berbobot Signalness [L], Validasi vs Literatur Resmi (ICECAT-1 ApJS 2023), Interpretasi Fisis Multi-Messenger, dan Perumusan Jawaban Pertanyaan Wajib.

---

## 🎯 1. Tanggung Jawab Notebook Utama
Anda memegang kendali atas astrofisika pembanding, validasi mutu, dan interpretasi fisis pada:
1. [`notebooks/03_estimasi_latar.ipynb`](../../notebooks/03_estimasi_latar.ipynb) — Kurasi katalog sumber sinar-gamma Fermi 4FGL-DR4 via VizieR.
2. [`notebooks/06_validasi.ipynb`](../../notebooks/06_validasi.ipynb) — Analisis lanjutan berbobot *signalness* [L], variasi *flux cuts*, dan penyusunan tabel validasi kuantitatif.
3. [`notebooks/07_interpretasi_fisika.ipynb`](../../notebooks/07_interpretasi_fisika.ipynb) — Sintesis mekanisme fotohadronik, batas detektor terbinning, dan draf jawaban 3 pertanyaan wajib Jalur D1.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Kurasi Katalog Ekstragalaktik & Verifikasi Epok
- [ ] Mengunduh dataset katalog Fermi-LAT 4FGL-DR4 melalui VizieR (`astroquery.vizier` atau rilis HEASARC).
- [ ] Menyaring sumber blazar teridentifikasi (`bll`, `fsrq`) dan kandidat blazar (`bcu`).
- [ ] Memverifikasi keselarasan epok koordinat langit (ICRS / J2000) dan mengekspor ke `data/processed/fermi_4fgl_curated.parquet`.

### 📅 MINGGU 2: Verifikasi Logika Asosiasi Spasial & Analisis Lanjutan [L] (Gerbang G2)
- [ ] Menjalankan rancangan analisis lanjutan sesuai Panduan Bab 9.5 D1 Poin 6:
  - Merancang pembobotan statistik oleh *signalness*: $S_{\text{weighted}} = \sum C_i \times \text{Signalness}_i$.
  - Menguji pemotongan fluks sumber terang (*flux cuts*).
- [ ] Memeriksa ketiadaan efek tepi daerah kesalahan pada algoritma Adrian.

### 📅 MINGGU 3: Benchmark Validasi & Sintesis Fisis (Gerbang G3)
- [ ] Menjalankan `notebooks/06_validasi.ipynb`:
  - Menyusun tabel validasi kuantitatif 6 kolom format LaTeX (`results/tables/tabel_validasi.tex`) membandingkan audit kita dengan publikasi resmi ICECAT-1 (Abbasi et al., ApJS 2023).
  - Melakukan audit penjaminan mutu Gerbang G3 (*Code Freeze*).
- [ ] Menjalankan `notebooks/07_interpretasi_fisika.ipynb`:
  - Merumuskan jawaban fisis atas pertanyaan wajib Bab 9.1 (dampak respons detektor terbinning).
  - Menyusun narasi ilmiah mekanisme fotohadronik $p\gamma \to \pi^+ \to \nu_\mu$ dan kaitan multi-messenger neutrino-gamma.
- [ ] Menulis draf **Bab 5 (Validasi dan Penjaminan Mutu)** dan **Bab 6 (Diskusi dan Jawaban Pertanyaan Wajib)** pada `sections/05_validasi.tex` dan `sections/06_diskusi.tex`.

### 📅 MINGGU 4: Audit Replikasi Silang Kelompok D1 (Gerbang G4)
- [ ] Memeriksa repositori kode Kelompok D1: apakah mereka menguji katalog lain, apakah terjadi *p-hacking*, dan bagaimana angka $N_{\text{cocok}}$ mereka dibanding kelompok kita.
- [ ] Membantu finalisasi naskah laporan tunggal dan materi mini-simposium.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Astrofisika Multi-Messenger & Penjaminan Mutu"]:::main --> B["Karakteristik Katalog Fermi 4FGL\n- Populasi Blazar: BLL, FSRQ, BCU\n- Spektrum Foton Gamma 50 MeV - 1 TeV\n- Distribusi Fluks Integral"]:::sub
    A --> C["Fisika Produksi Neutrino Hadronik\n- Interaksi p + gamma -> Delta+ -> n + pi+\n- Peluruhan pi+ -> mu+ + nu_mu\n- Peluruhan pi0 -> gamma + gamma"]:::sub
    
    B --> D["Analisis Lanjutan & Uji Sensitivitas\n- Pembobotan Statistik oleh Signalness\n- Pengaruh Flux Cuts Sumber Terang\n- Evaluasi Penalti Trial Factor"]:::main
    C --> D

    D --> E["Penjaminan Mutu & Validasi G3/G4\n- Benchmark vs Publikasi ApJS 2023\n- Jawaban 3 Pertanyaan Wajib D1\n- Audit Kepatuhan Replikasi Silang"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa daerah kesalahan yang luas membuat cross-match mudah "berhasil" secara kebetulan?**
   * *Jawaban:* Probabilitas kebetulan acak menemukan sumber katalog di dalam daerah kesalahan berbanding lurus dengan luas sudut padat ($\Omega \approx \pi r_{\text{err}}^2$) dikalikan kerapatan spasial sumber di langit ($\rho$). Pada katalog 4FGL yang memiliki ribuan blazar, jika daerah kesalahan mencapai beberapa derajat persegi, nilai ekspektasi acak $\mu = \rho \Omega$ mendekati satu atau lebih, sehingga kecocokan spasial hampir pasti terjadi tanpa korelasi fisis nyata.
2. **Apa arti fisis signalness, dan mengapa ia bukan probabilitas bahwa sebuah alert berasal dari sumber tertentu?**
   * *Jawaban:* Nilai *signalness* adalah rasio fluks astrofisika difus terhadap total fluks (astrofisika + latar belakang atmosferik) pada energi dan deklinasi event tersebut. *Signalness* mengukur kemurnian asal astrofisika difus secara global, bukan probabilitas bersyarat terhadap koordinat atau objek tertentu di langit.
3. **Mengapa korelasi neutrino energi tinggi dengan sinar-gamma tidak selalu serempak?**
   * *Jawaban:* Pada kondisi kerapatan radiasi foton target yang sangat pekat di sekitar inti jet blazar, medium menjadi tidak tembus (*optically thick*) terhadap sinar-gamma TeV melalui proses pembentukan pasangan elektron-positron ($\gamma\gamma \to e^+e^-$), sehingga foton gamma terserap dan di-kaskadekan ke energi lebih rendah. Sebaliknya, neutrino tidak berinteraksi elektromagnetik dan keluar tanpa halangan (*neutrino-bright, gamma-suppressed*).
