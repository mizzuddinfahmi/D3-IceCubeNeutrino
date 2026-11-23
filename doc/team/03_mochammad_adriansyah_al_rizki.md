# 📈 Panduan Spesialisasi & Rencana Kerja: Mochammad Adriansyah Al Rizki
### Analis Statistik Jalur D (Spesialis Poisson, Scrambling, & Trial Factor)
**NIM:** 182231047 | **Peran Resmi:** Analis Statistik Kelompok  
**Fokus Spesialisasi:** Formulasi Probabilitas Poisson Jendela Waktu, Pemindaian Grid 2D $[t_0, \Delta t]$, Komparasi *Time-Integrated* vs *Time-Dependent*, Algoritma *In-Season Time Scrambling* (D2) & *RA Scrambling* (D1), Perhitungan Signifikansi Post-Trial ($\sigma$).

---

## 🎯 1. Gambaran Umum Peran & Tanggung Jawab Matematis
Sebagai Analis Statistik, Anda adalah jembatan kuantitatif paling krusial antara data observasi dan penemuan ilmiah (*discovery claim*). Anda bertugas memastikan bahwa temuan semburan neutrino (*neutrino flare*) pada akhir 2014 bukan merupakan fluktuasi acak semu (*false positive*), serta mengukur derajat kepastian statistiknya secara ketat.

### Kepemilikan Berkas Notebook Utama:
1. [`notebooks/04_inferensi_statistik.ipynb`](../../notebooks/04_inferensi_statistik.ipynb) — Pemindaian grid 2D Poisson & komparasi time-integrated.
2. [`notebooks/05_ketidakpastian.ipynb`](../../notebooks/05_ketidakpastian.ipynb) — *In-season time scrambling* ($M \ge 1.000$) & trial factor.
3. [`notebooks/D1_03_ra_scrambling.ipynb`](../../notebooks/D1_03_ra_scrambling.ipynb) — Randomisasi spasial RA alert ($M \ge 1.000$) & p-value D1.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Penyiapan Formulasi Matematika & Unit Test
- [x] Memvalidasi fungsi probabilitas Poisson survival `pdtrc` dan konversi signifikansi Gauss pada Notebook 00.
- [ ] Menyusun kerangka skrip pemindaian jendela waktu 2D pada data tiruan (*dummy grid scan*).
- [ ] Menetapkan parameter pemindaian pra-registrasi: $\Delta t \in [10, 300]\text{ hari}$, langkah grid $t_0 \le 5\text{ hari}$.

### 📅 MINGGU 2: Eksekusi Window Scan Poisson & Uji Null Test (Gerbang G2)
- [ ] Menjalankan `notebooks/04_inferensi_statistik.ipynb`:
  - Membaca event terfilter ($r \le 5{,}0^\circ$) dan laju latar belakang per musim `bkg_rates.json`.
  - Menghitung nilai ekspektasi latar belakang untuk setiap jendela waktu:
    $$\mu_b = \sum_{s} R_{\text{bkg}}^s \times \Delta t_{\text{eff}}^s$$
  - Menghitung probabilitas Poisson kumulatif:
    $$P(N \ge k \mid \mu_b) = 1 - \sum_{n=0}^{k-1} \frac{\mu_b^n e^{-\mu_b}}{n!}$$
  - Menemukan parameter jendela optimal $(t_0^{\text{best}}, \Delta t^{\text{best}})$ yang meminimalkan $p$-value lokal ($p_{\text{lokal, min}}$) dan menaksir kelebihan sinyal $\hat{n}_s = k - \mu_b$.
- [ ] **Komparasi Wajib (Panduan Bab 9.5 D2 Poin 5):**
  - Menghitung probabilitas Poisson kumulatif seluruh 9,5 tahun ($N_{\text{total}}, \mu_{b,\text{total}} \to p_{\text{time-int}}, \sigma_{\text{time-int}}$).
  - Mengekspor matriks komparasi ke `data/processed/time_integrated_vs_dependent.json`.
- [ ] Melakukan **Null Test Sintetik** pada data teracak untuk memastikan Gerbang G2 lulus.
- [ ] Menghasilkan *heatmap* 2D lanskap $p$-value: `results/figures/fig05_scan_jendela_waktu.pdf`.

### 📅 MINGGU 3: Simulasi Monte Carlo Scrambling & Signifikansi Post-Trial (Gerbang G3)
- [ ] Menjalankan `notebooks/05_ketidakpastian.ipynb`:
  - Menjalankan $M = 1.000$ iterasi *in-season time scrambling* (mengacak MJD hanya di dalam batas musim masing-masing dengan `SEED = 42`).
  - Menghitung signifikansi *post-trial*:
    $$p_{\text{post-trial}} = \frac{\sum I(p_{\min}^{\text{scrambled}} \le p_{\text{lokal, min}}) + 1}{M + 1}$$
  - Mengonversi ke deviasi standar Gauss: $Z = \Phi^{-1}(1 - p_{\text{post-trial}})$.
  - Menyimpan hasil akhir ke `results/tables/hasil_utama.json`.
  - Menguji kepekaan variasi radius ($4{,}0^\circ, 5{,}0^\circ, 6{,}0^\circ$).
  - Membuat histogram distribusi null: `fig06_distribusi_trial_null.pdf`.
- [ ] Menjalankan `notebooks/D1_03_ra_scrambling.ipynb`:
  - Menjalankan $M = 1.000$ pengacakan Right Ascension alert ICECAT-1.
  - Menghitung $p$-value spasial D1 dan menyimpan ke `results/tables/hasil_d1_crossmatch.json`.
  - Membuat histogram null D1: `d1_fig05_histogram_scrambling_ncocok.pdf`.

### 📅 MINGGU 4: Penulisan Bab Metode/Hasil & Replikasi Silang
- [ ] Menulis draf isi **Bab 3 (Metode)** dan **Bab 4 (Hasil)** pada naskah laporan: merinci algoritma Poisson, prosedur dua jenis scrambling, dan tabel hasil kuantitatif.
- [ ] Memandu verifikator kelompok mitra agar simulasi scrambling dapat direplikasi dengan toleransi numerik yang wajar.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef formula fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef scan fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;
    classDef trial fill:#b71c1c,stroke:#ef5350,stroke-width:2px,color:#ffffff;
    classDef sig fill:#1b5e20,stroke:#43a047,stroke-width:2px,color:#ffffff;

    A["Ekspektasi Latar Belakang\nμ_b = Σ (R_bkg^s × Δt_eff^s)"]:::formula --> B["Pemindaian Grid 2D [t0, Δt]\nHitung P(N >= k | μ_b)"]:::scan
    B --> C["Jendela Optimal\np_lokal,min & n̂_s = k - μ_b"]:::scan
    C --> D["Look-Elsewhere Effect\n(Trial Factor Akibat Banyak Pengujian)"]:::trial
    D --> E["In-Season Scrambling (M >= 1000)\nDistribusi Null H0"]:::trial
    E --> F["Signifikansi Akhir Post-Trial\np_post-trial -> Z (σ)"]:::sig
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa nilai $p$-value lokal terkecil dari hasil scan tidak boleh langsung dilaporkan sebagai signifikansi akhir?**
   * *Jawaban:* Karena pemindaian ratusan jendela waktu $[t_0, \Delta t]$ melibatkan uji hipotesis majemuk (*multiple hypothesis testing / look-elsewhere effect*). Secara kebetulan acak, fluktuasi latar belakang pasti akan menghasilkan nilai $p$ yang sangat kecil pada suatu jendela tertentu. Kita wajib mengoreksinya dengan faktor *trial* melalui simulasi *Monte Carlo scrambling* untuk memperoleh signifikansi *post-trial*.
2. **Mengapa pengacakan waktu (time scrambling) pada D2 harus dilakukan di dalam musim (in-season)?**
   * *Jawaban:* Konfigurasi detektor IceCube dan laju deteksi per satuan waktu berbeda drastis antar musim (IC40 memiliki 40 string, sedangkan IC86 memiliki 86 string). Jika waktu diacak melintasi seluruh 9,5 tahun, kita akan mencampuradukkan event dari musim ber-laju tinggi ke musim ber-laju rendah, sehingga merusak struktur waktu operasional (*livetime*) riil detektor.
3. **Bagaimana perbedaan antara Randomisasi RA (D1) dan Randomisasi Waktu (D2)?**
   * *Jawaban:* 
     - **D1 (Randomisasi RA):** Mengacak Asensio Rekta alert secara seragam di $[0, 360^\circ)$ sambil mempertahankan deklinasi $\delta$ dan daerah kesalahan. Tujuannya menguji apakah korelasi *spasial* alert dengan blazar melebihi kebetulan acak.
     - **D2 (Randomisasi Waktu):** Mengacak waktu kedatangan (MJD) di dalam musim yang sama sambil mempertahankan koordinat bola langit $(\alpha, \delta)$. Tujuannya menguji apakah pengelompokan *temporal* event di sekitar TXS melebihi kebetulan acak.
