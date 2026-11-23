# 📓 Panduan Teknis & Arsitektur Pipeline Notebook Jalur D1
### Proyek Akhir Fisika Partikel: Analisis Data Neutrino IceCube (Nobel Fisika 2026)
**Kelompok:** D3 | **Sub-Jalur Resmi:** D1 — Katalog Alert ICECAT-1 dan *Cross-Match* Sumber Astrofisika  
**Lingkungan Eksekusi:** Kernel `icecube-uas` (Python 3.12, Astropy, SciPy, NumPy, Pandas, Matplotlib)

---

## 🗺️ Peta Ketergantungan Eksekusi Antar-Notebook

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef data fill:#004d40,stroke:#00796b,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#1b5e20,stroke:#388e3c,stroke-width:2px,color:#ffffff;

    NB00["00_test_environment.ipynb\n(Verifikasi Dependensi & Kernel)"]:::main --> NB01
    
    RawIce[("data/raw/icecat/\nIceCube_Gold_Bronze_Tracks.csv")]:::data --> NB01["01_akuisisi_audit_data.ipynb\n(Audit 348 Alert, Verifikasi Kolom, G0 & G1)"]:::main
    
    NB01 --> CleanIce[("data/processed/icecat_clean.parquet\nringkasan_audit_icecat.json")]:::data
    
    CleanIce --> NB02["02_transformasi_visualisasi.ipynb\n(Transformasi Galaktik, 4 Plot Wajib D1 & Mollweide)"]:::main
    NB02 --> FigsM1[("results/figures/fig01 s.d. fig04\n(Energi, Signalness, Area, Galaktik)")]:::out
    
    CleanIce --> NB03["03_estimasi_latar.ipynb\n(Kurasi Katalog Fermi-LAT 4FGL & Pra-Registrasi)"]:::main
    CatFermi[("Katalog Fermi-LAT 4FGL-DR4\n(VizieR / HEASARC)")]:::data --> NB03
    RegDoc[("logs/rencana_analisis.md")]:::data --> NB03
    
    NB03 --> CleanFermi[("data/processed/fermi_4fgl_curated.parquet")]:::data
    
    CleanIce --> NB04["04_inferensi_statistik.ipynb\n(Algoritma Cross-Match Spasial: Hitung N_cocok)"]:::main
    CleanFermi --> NB04
    
    NB04 --> MatchedData[("data/processed/matches_observed.json\npeta_crossmatch_langit.pdf")]:::data
    
    CleanIce --> NB05["05_ketidakpastian.ipynb\n(Simulasi Monte Carlo RA Scrambling M >= 1000)"]:::main
    CleanFermi --> NB05
    MatchedData --> NB05
    
    NB05 --> NullDist[("results/tables/hasil_d1_crossmatch.json\nfig05_histogram_scrambling.pdf")]:::out
    
    CleanIce --> NB06["06_validasi.ipynb\n(Analisis Lanjutan [L]: Bobot Signalness & Flux-Cuts)"]:::main
    CleanFermi --> NB06
    NullDist --> NB06
    
    NB06 --> AdvResults[("results/tables/tabel_analisis_lanjutan.json\ntabel_validasi.tex")]:::out
    
    AdvResults --> NB07["07_interpretasi_fisika.ipynb\n(Sintesis Multi-Messenger & Jawaban Pertanyaan Wajib)"]:::main
    NullDist --> NB07
    FigsM1 --> NB07
    
    NB07 --> Laporan["Naskah Laporan Akhir (doc/report/laporan.pdf)\n& Bahan Presentasi Mini-Simposium"]:::out
```

---

## 📋 Spesifikasi Rinci 7 Notebook Analisis Jalur D1

### 🧪 `00_test_environment.ipynb` — Verifikasi Lingkungan Komputasi
* **Tujuan:** Memverifikasi ketersediaan pustaka ilmiah (`numpy`, `scipy`, `astropy`, `pandas`, `matplotlib`), fungsi trigonometri bola di `src/utils.py`, dan ketiadaan error lingkungan.
* **Penanggung Jawab:** Muhammad Izzuddin Fahmi (Koordinator)

---

### 📥 `01_akuisisi_audit_data.ipynb` — Akuisisi & Audit Data ICECAT-1 (Gerbang G0 & G1)
* **Tujuan:** Mengaudit 348 peristiwa *alert tracks* (Gold & Bronze) dari katalog ICECAT-1 (2011–2021).
* **Variabel Kunci:** `Event_ID`, `MJD`, `RA_deg`, `Dec_deg`, `Err_rad_90_deg`, `log10_E_GeV`, `Signalness`, `Class`.
* **Prosedur:**
  1. Verifikasi integritas kriptografis berkas mentah via hash SHA-256.
  2. Uji batas fisis variabel: $\alpha \in [0^\circ, 360^\circ)$, $\delta \in [-90^\circ, +90^\circ]$, $r_{90} > 0^\circ$, $\text{Signalness} \in [0, 1]$.
  3. Menyimpan data bersih berformat efisien ke `data/processed/icecat_clean.parquet`.
* **Penanggung Jawab:** Muhammad Azzam Rahmadani

---

### 🌌 `02_transformasi_visualisasi.ipynb` — Transformasi Astrometri & 4 Gambar Wajib D1
* **Tujuan:** Mengonversi koordinat ekuatorial ke koordinat galaktik dan memproduksi 4 grafik distribusi wajib Panduan Bab 9.5 D1:
  1. `fig01_distribusi_energi.pdf`: Histogram distribusi energi deposit/rekonstruksi $\log_{10}(E/\text{GeV})$.
  2. `fig02_distribusi_signalness.pdf`: Histogram nilai *signalness* (komparasi kategori Gold vs Bronze).
  3. `fig03_luas_daerah_kesalahan.pdf`: Histogram luas daerah ketidakpastian sudut ($\Omega \approx \pi r_{90}^2$ dalam $\text{derajat}^2$).
  4. `fig04_distribusi_lintang_galaktik.pdf`: Distribusi lintang galaktik ($b$) membuktikan dominasi asal ekstragalaktik.
  5. `fig00_peta_langit_mollweide.pdf`: Peta bola langit proyeksi Mollweide menampilkan seluruh alert.
* **Penanggung Jawab:** Muhammad Azzam Rahmadani

---

### 🔭 `03_estimasi_latar.ipynb` (Kurasi Katalog Sumber Gamma Fermi-LAT 4FGL)
* **Tujuan:** Mengunduh dan mengurasi katalog pembanding sinar-gamma sesuai pra-registrasi resmi di [`logs/rencana_analisis.md`](../logs/rencana_analisis.md).
* **Prosedur:**
  1. Mengunduh data Fermi-LAT 4FGL-DR4 melalui VizieR (`astroquery.vizier` atau rilis FSSC).
  2. Memfilter kelas sumber terasosiasi: Blazar (`bll`, `fsrq`) dan kandidat blazar (`bcu`).
  3. Menyeragamkan koordinat astrometris ke kerangka acuan ICRS / J2000.
  4. Menyimpan dataset kurasi ke `data/processed/fermi_4fgl_curated.parquet`.
* **Penanggung Jawab:** Muhammad Salman Salim Barabud

---

### 🎯 `04_inferensi_statistik.ipynb` — Algoritma Cross-Match Spasial Teramati
* **Tujuan:** Menghitung jumlah asosiasi spasial nyata antara alert IceCube dan sumber katalog Fermi 4FGL.
* **Prosedur:**
  1. Menghitung jarak sudut pemisahan geosentris $\psi_{ij}$ antara tiap alert $i$ dan sumber $j$.
  2. Menentukan kondisi kecocokan: $\psi_{ij} \le r_{90, i}$.
  3. Menerapkan aturan pra-registrasi: Satu alert dihitung paling banyak 1 kali (*unique matched alert*) untuk memperoleh nilai teramati $N_{\text{cocok}}^{\text{obs}}$.
  4. Menyimpan daftar pasangan cocok dan koordinatnya ke `data/processed/matches_observed.json`.
* **Penanggung Jawab:** Muhammad Salman Salim Barabud & Mochammad Adriansyah Al Rizki

---

### 🎲 `05_ketidakpastian.ipynb` — Simulasi Monte Carlo RA Scrambling ($M \ge 1.000$)
* **Tujuan:** Membangun distribusi hipotesis null ($H_0$) kebetulan murni dan menghitung $p$-value empiris.
* **Prosedur:**
  1. Melakukan pengacakan Asensio Rekta $\alpha \sim \text{Uniform}[0^\circ, 360^\circ)$ sebanyak $M = 1.000$ iterasi.
  2. Mempertahankan nilai Deklinasi ($\delta$) dan ukuran kontur kesalahan ($r_{90}$) pada setiap alert.
  3. Menghitung distribusi frekuensi $N_{\text{cocok}}^{\text{null}}$.
  4. Menghitung nilai ekspektasi $\langle N_{\text{cocok}}^{\text{null}} \rangle$ dan $p$-value:
     $$p = \frac{\sum_{m=1}^{M} \mathbb{I}(N_{\text{cocok}}^{(m)} \ge N_{\text{cocok}}^{\text{obs}})}{M}$$
  5. Menghasilkan grafik histogram `fig05_histogram_scrambling.pdf` dengan garis penanda nilai teramati.
* **Penanggung Jawab:** Mochammad Adriansyah Al Rizki

---

### 📈 `06_validasi.ipynb` — Analisis Lanjutan [L] & Uji Sensitivitas Trial Factor
* **Tujuan:** Menguji signifikansi lanjutan sesuai Panduan Bab 9.5 D1 Poin 6.
* **Prosedur:**
  1. **Pembobotan Signalness:** Menghitung skor statistik terbobot $S_{\text{weighted}} = \sum \text{Signalness}_i$ vs distribusi acak.
  2. **Sub-Sampel Sumber Terang:** Menguji korelasi terhadap kuartil teratas fluks sinar-gamma Fermi 4FGL ($F_\gamma$).
  3. **Koreksi Trial Factor:** Menghitung penalti pengujian hipotesis ganda secara transparan.
  4. Menyusun tabel perbandingan kuantitatif format LaTeX ke `results/tables/tabel_analisis_lanjutan.tex`.
* **Penanggung Jawab:** Mochammad Adriansyah Al Rizki & Muhammad Salman Salim Barabud

---

### 🔬 `07_interpretasi_fisika.ipynb` — Sintesis Multi-Messenger & Jawaban Pertanyaan Wajib
* **Tujuan:** Merumuskan interpretasi ilmiah fisis dan menyusun draf jawaban resmi atas pertanyaan ujian panduan.
* **Materi Pembahasan:**
  1. *Pertanyaan Wajib D1.1:* Mengapa daerah kesalahan yang luas membuat *cross-match* mudah "berhasil" secara kebetulan?
  2. *Pertanyaan Wajib D1.2:* Berapa banyak katalog dan aturan seleksi yang diuji, dan bagaimana koreksi *trial factor* memengaruhi interpretasi $p$-value?
  3. *Pertanyaan Wajib D1.3:* Apa arti fisis sejati *signalness*, dan mengapa *signalness* bukan probabilitas bahwa sebuah alert berasal dari sumber tertentu?
  4. *Pertanyaan Wajib 9.1:* Informasi apa yang hilang akibat respons detektor dirilis dalam bentuk terbinning?
  5. Konteks mekanisme fotohadronik ($p\gamma \to \Delta^+ \to n\pi^+ \to n\mu^+\nu_\mu$) pada blazar astrofisika.
* **Penanggung Jawab:** Muhammad Salman Salim Barabud & Muhammad Izzuddin Fahmi
