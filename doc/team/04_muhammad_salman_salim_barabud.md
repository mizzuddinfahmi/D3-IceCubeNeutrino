# 🔬 Panduan Spesialisasi & Rencana Kerja: Muhammad Salman Salim Barabud
### Analis Fisika & Penjamin Mutu (Spesialis Cross-Match, Benchmark, & QA)
**NIM:** 182231057 | **Peran Resmi:** Analis Fisika / Penjamin Mutu Kelompok  
**Fokus Spesialisasi:** Eksekusi Cross-match Spasial Alert vs Fermi-LAT 4FGL (D1), Interpretasi Mekanisme Fotohadronik ($p\gamma$), Validasi Benchmark vs *Science 2018* (Fig S4/S5), Penegakan Hierarki Klaim Ilmiah, & Audit Ketertelusuran (*Traceability*).

---

## 🎯 1. Gambaran Umum Peran & Tanggung Jawab Ilmiah
Sebagai Analis Fisika dan Penjamin Mutu (*Quality Assurance*), Anda memegang dua peran vital:
1. **Penjaga Validitas Ilmiah:** Memastikan hasil kalkulasi numerik diterjemahkan secara tepat ke dalam konsep fisika partikel dan astrofisika energi tinggi tanpa membuat kesimpulan yang berlebihan (*overclaiming*).
2. **Penjaga Kepatuhan Mutu (QA):** Memastikan setiap klaim dan angka pada laporan akhir memiliki jejak telusur (*traceability*) ke sel aktif notebook atau berkas tabel JSON, serta memastikan pemenuhan **Gerbang Mutu G3 & G4**.

### Kepemilikan Berkas Notebook Utama:
1. [`notebooks/D1_02_crossmatch.ipynb`](../../notebooks/D1_02_crossmatch.ipynb) — Pencocokan spasial alert vs Fermi 4FGL.
2. [`notebooks/06_validasi.ipynb`](../../notebooks/06_validasi.ipynb) — Validasi benchmark vs tabel resmi publikasi *Science 2018*.
3. [`notebooks/07_interpretasi_fisika.ipynb`](../../notebooks/07_interpretasi_fisika.ipynb) — Sintesis fisika multi-messenger & jawaban pertanyaan wajib.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Penyiapan Katalog Sumber & Tinjauan Pustaka
- [x] Mengaudit ketersediaan tabel resmi publikasi: `Fig_S4_tabulated.txt` (kurva kumulatif) dan `Fig_S5_tabulated.txt` (profil flare).
- [ ] Mengunduh dan memverifikasi katalog sumber sinar gamma **Fermi-LAT 4FGL-DR4** (katalog VizieR `J/ApJS/247/33`).
- [ ] Menyaring sumber-sumber kelas blazar aktif: `bll` (BL Lac), `fsrq` (Flat Spectrum Radio Quasar), dan `bcu` (Blazar Candidate of Uncertain type).
- [ ] Membaca makalah rujukan utama di folder [`doc/reference/`](../doc/reference/): *Science 2018 (Flare TXS)* dan *ApJS 2023 (Katalog ICECAT-1)*.

### 📅 MINGGU 2: Eksekusi Cross-Match Spasial D1 & Evaluasi Efek Tepi
- [ ] Menjalankan `notebooks/D1_02_crossmatch.ipynb`:
  - Menghitung jarak sudut pemisahan $\psi_{ij}$ antara alert ICECAT-1 dan blazar 4FGL via formula hukum cosinus bola `angsep`.
  - Mengidentifikasi pasangan cocok: $\psi_{ij} \le r_{\text{err}, i}$ ($r_{90}$ kontur galat alert).
  - Menghitung nilai teramati $N_{\text{cocok}}^{\text{obs}}$ dengan kebijakan *unique matched alert*.
  - Menyimpan daftar pasangan ke `data/processed/matches_observed.json`.
  - Memetakan sebaran spasial pasangan cocok pada peta bola langit: `results/figures/d1_peta_crossmatch.pdf`.
  - **Evaluasi Efek Tepi (*Boundary Effect*):** Memastikan daerah kesalahan alert di dekat batas cakupan katalog tidak menimbulkan bias artifisial.

### 📅 MINGGU 3: Validasi Benchmark Science 2018 & Code Freeze (Gerbang G3)
- [ ] Menjalankan `notebooks/06_validasi.ipynb`:
  - Membandingkan kurva kumulatif rekonstruksi kelompok vs data resmi `Fig_S4_tabulated.txt`.
  - Membandingkan parameter jendela flare teramati ($t_0, \Delta t, \hat{n}_s, \sigma$) vs hasil resmi makalah *Science 361, 147 (2018)*.
  - Membangun *overlay plot*: `results/figures/fig07_validasi_science2018.pdf`.
  - Menyusun tabel validasi ilmiah format LaTeX: `results/tables/tabel_validasi.tex`.
  - Memberikan penjelasan fisis mengapa terdapat perbedaan numerik halus (faktor rilis data publik terbinning vs per-event internal likelihood IceCube).
- [ ] **Penegakan Code Freeze (v1.0):** Menguji seluruh 11 notebook pada komputer bersih untuk menjamin reprodusibilitas penuh sebelum replikasi.

### 📅 MINGGU 4: Interpretasi Multi-Messenger, Pertanyaan Wajib, & Simposium
- [ ] Menjalankan `notebooks/07_interpretasi_fisika.ipynb`:
  - Merumuskan jawaban formal terstruktur atas **Pertanyaan Wajib Umum Bab 9.1** dan **4 Pertanyaan Wajib Jalur D Bab 9.5**.
  - Mengekspor narasi ilmiah ke `results/tables/ringkasan_fisis.json`.
- [ ] Menulis isi **Bab 5 (Validasi)**, **Bab 6 (Diskusi & Keterbatasan)**, dan **Bab 7 (Kesimpulan)** pada naskah laporan `laporan.tex`.
- [ ] Menegakkan **Hierarki Klaim Ilmiah:** Mengeliminasi frasa spekulatif/absolut (hindari kata "membuktikan", gunakan "konsisten dengan ekspektasi akselerasi hadronik dengan signifikansi $X\sigma$").
- [ ] Menyiapkan materi presentasi tanya jawab untuk mini-simposium kelas.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart LR
    classDef hadronNode fill:#311b92,stroke:#7e57c2,stroke-width:2px,color:#ffffff;
    classDef decayNode fill:#e65100,stroke:#ff9800,stroke-width:2px,color:#ffffff;
    classDef nuNode fill:#1b5e20,stroke:#66bb6a,stroke-width:2px,color:#ffffff;
    classDef gammaNode fill:#b71c1c,stroke:#ef5350,stroke-width:2px,color:#ffffff;

    p["Proton Ultra-Relativistik\n(Akselerasi di Jet Blazar)"]:::hadronNode -->|Tumbukan foton target| Delta["Resonansi Delta Δ⁺"]:::hadronNode
    Delta --> PiPlus["π⁺ (Pion Bermuatan)"]:::decayNode
    Delta --> PiZero["π⁰ (Pion Netral)"]:::decayNode

    PiPlus --> Muon["Peluruhan Leptonik:\nμ⁺ + ν_μ -> e⁺ + ν_e + ν̄_μ + ν_μ"]:::nuNode
    Muon --> NuOut["Neutrino Energi Tinggi (PeV)\nDeteksi IceCube (Muon Track)"]:::nuNode

    PiZero --> GammaOut["Peluruhan Elektromagnetik:\nγ + γ (Sinar Gamma GeV-TeV)\nDeteksi Fermi-LAT & MAGIC"]:::gammaNode
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Bagaimana mekanisme produksi neutrino dan sinar gamma saling terikat di dalam jet blazar?**
   * *Jawaban:* Melalui proses fotohadronik ($p\gamma$). Proton energi ultra-tinggi menabrak foton radiasi target membentuk resonansi $\Delta^+$. Peluruhan pion bermuatan $\pi^+ \to \mu^+ \nu_\mu \to e^+ \nu_e \bar{\nu}_\mu \nu_\mu$ menghasilkan neutrino energi tinggi, sementara peluruhan pion netral $\pi^0 \to \gamma\gamma$ menghasilkan foton sinar gamma energi tinggi. Karena lahir dari populasi proton induk yang sama, semburan neutrino diharapkan berkorelasi secara temporal dan spasial dengan kilatan sinar gamma.
2. **Apa yang dapat dan TIDAK dapat dikatakan tentang korelasi neutrino dengan kilatan gamma dari satu sumber saja?**
   * *Jawaban:* 
     - **Yang DAPAT dikatakan:** Terdapat bukti statistik signifikan bahwa emisi neutrino bertepatan secara spasial dan temporal dengan keadaan aktif blazar, konsisten dengan model akselerasi hadronik.
     - **Yang TIDAK DAPAT dikatakan:** Kita tidak dapat mengklaim bahwa *seluruh* radiasi sinar gamma berasal dari interaksi hadronik, karena proses leptonik murni (seperti *Synchrotron Self-Compton / SSC*) juga mampu menghasilkan sinar gamma GeV tanpa memproduksi satu pun neutrino.
3. **Informasi apa yang hilang karena respons detektor dirilis dalam bentuk terbinning (Pertanyaan Wajib Bab 9.1)?**
   * *Jawaban:* Rilis data publik menyediakan luas efektif detektor ($A_{\text{eff}}$) dan resolusi sudut yang di-binning secara kasar berdasarkan rentang energi dan deklinasi (misalnya hanya beberapa bin deklinasi). Akibatnya, bobot rekonstruksi per-event individual tidak seakurat simulasi internal penuh Monte Carlo IceCube, sehingga nilai Test Statistic ($TS$) atau signifikansi yang diperoleh cenderung sedikit lebih rendah (konservatif) dibandingkan hasil internal kolaborasi IceCube.
