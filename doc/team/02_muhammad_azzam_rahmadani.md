# 📊 Panduan Spesialisasi & Rencana Kerja: Muhammad Azzam Rahmadani
### Analis Data Jalur D (Spesialis TXS 0506+056, ICECAT-1 & Livetime)
**NIM:** 182221041 | **Peran Resmi:** Analis Data Kelompok  
**Fokus Spesialisasi:** Kurasi Data 6 Musim TXS & 348 Alert ICECAT-1, Audit Integritas (G0/G1), Ekstraksi Livetime & Laju Detektor, Plotting Kurva Kumulatif Waktu & 4 Gambar Distribusi Wajib D1.

---

## 🎯 1. Gambaran Umum Peran & Tanggung Jawab Teknis
Sebagai Analis Data, Anda memegang kendali atas pintu masuk seluruh dataset observasi astronomi neutrino. Kualitas dan kebersihan data yang Anda hasilkan menentukan keabsahan seluruh kesimpulan statistik tim. Anda bertanggung jawab penuh atas pemenuhan **Gerbang Mutu G0 & G1**.

### Kepemilikan Berkas Notebook Utama:
1. [`notebooks/01_akuisisi_audit_data.ipynb`](../../notebooks/01_akuisisi_audit_data.ipynb) — Audit data mentah 6 musim TXS.
2. [`notebooks/02_transformasi_visualisasi.ipynb`](../../notebooks/02_transformasi_visualisasi.ipynb) — Astrometri galaktik & 3 Gambar Tonggak M1.
3. [`notebooks/03_estimasi_latar.ipynb`](../../notebooks/03_estimasi_latar.ipynb) — Ekstraksi livetime & kurva kumulatif waktu.
4. [`notebooks/D1_01_icecat_audit.ipynb`](../../notebooks/D1_01_icecat_audit.ipynb) — Audit 348 alert & 4 gambar distribusi khusus D1.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Audit Data Mentah, Verifikasi Checksum, & Plot Awal (G0 & G1)
- [x] Membuka seluruh berkas data mentah tanpa galat format (G0 Lulus).
- [x] Mencatat dan memverifikasi checksum SHA-256 pada [`logs/checksum_data_mentah.txt`](../../logs/checksum_data_mentah.txt).
- [ ] Menjalankan `notebooks/01_akuisisi_audit_data.ipynb`:
  - Menggabungkan 6 musim (`events_IC40.txt` s.d. `events_IC86c.txt`, total 1.257 event).
  - Memverifikasi rentang nilai fisis ($\alpha \in [0, 360^\circ]$, $\delta \in [-90, +90^\circ]$, $\sigma > 0$, $\text{MJD} \in [54567, 58057]$).
  - Mengekspor data bersih ke `data/processed/events_clean.parquet` dan `season_summary.csv`.
- [ ] Menjalankan `notebooks/D1_01_icecat_audit.ipynb`:
  - Memuat 348 alert track katalog ICECAT-1.
  - Menghasilkan **4 Gambar Distribusi Wajib D1**: `d1_fig01` (energi), `d1_fig02` (signalness), `d1_fig03` (luas daerah kesalahan), dan `d1_fig04` (peta langit galaktik).
- [ ] Memperbarui log audit kualitas data pada [`logs/data_quality_log.md`](../../logs/data_quality_log.md) untuk menyelesaikan Gerbang G1.

### 📅 MINGGU 2: Astrometri, Normalisasi Livetime, & Kurva Kumulatif
- [ ] Menjalankan `notebooks/02_transformasi_visualisasi.ipynb`:
  - Menghitung koordinat galaktik $(l, b)$ via `SkyCoord`.
  - Menerapkan filter sudut pra-registrasi $r \le 5{,}0^\circ$ di sekitar TXS 0506+056 ($77{,}358^\circ, +5{,}693^\circ$).
  - Menghasilkan **3 Gambar Tonggak M1**: `fig01_distribusi_energi.pdf`, `fig02_peta_langit_txs.pdf`, dan `fig03_mjd_vs_energi.pdf`.
- [ ] Menjalankan `notebooks/03_estimasi_latar.ipynb`:
  - Membaca `list_of_samples.txt` untuk mengekstrak hari operasional detektor (*livetime*) per musim.
  - Menghitung laju latar belakang stabil $R_{\text{bkg}}^s$ dan menyimpannya ke `data/processed/bkg_rates.json`.
  - Membangun kurva akumulasi event teramati vs MJD (`fig04_kurva_kumulatif_mjd.pdf`) yang memperlihatkan tanjakan curam pada akhir 2014.

### 📅 MINGGU 3: Asistensi Scrambling & Audit Kualitas Data Akhir
- [ ] Mendukung Analis Statistik dalam penyusunan matriks pengacakan waktu (*in-season time shuffling*).
- [ ] Memastikan tidak ada kebocoran data (*data leakage*) antar musim selama proses scrambling.
- [ ] Menulis draf isi **Bab 2 (Data)** pada naskah laporan: mendeskripsikan karakteristik 6 musim TXS, seleksi alert ICECAT-1, dan parameter detektor.

### 📅 MINGGU 4: Replikasi Data & Verifikasi Kelompok Mitra
- [ ] Memastikan berkas `data/processed/` dapat dimuat secara instan oleh kelompok mitra dalam uji replikasi silang.
- [ ] Memeriksa kualitas visual seluruh gambar grafik (format PDF vektor 300 DPI, label sumbu baku KaTeX) agar siap cetak di poster A1.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart LR
    classDef stepNode fill:#006064,stroke:#00acc1,stroke-width:2px,color:#ffffff;
    classDef mathNode fill:#1b5e20,stroke:#43a047,stroke-width:2px,color:#ffffff;
    classDef warnNode fill:#b71c1c,stroke:#ef5350,stroke-width:2px,color:#ffffff;

    A["Data Mentah 6 Musim TXS\n1.257 Event (2008-2017)"]:::stepNode --> B["Transformasi Astrometri\n(RA, Dec) -> (l, b)\nFilter Sudut r <= 5.0 deg"]:::stepNode
    B --> C["Karakterisasi Detektor\nEkstraksi Livetime per Musim\nlist_of_samples.txt"]:::mathNode
    C --> D["Normalisasi Laju Latar\nR_bkg = N_on / Livetime"]:::mathNode
    D --> E["Kurva Kumulatif Event\nDeteksi Deviasi Tanjakan Flare"]:::warnNode
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa kita tidak boleh membagi total event dengan total hari kalender tanpa memperhatikan livetime musim?**
   * *Jawaban:* Karena detektor IceCube beroperasi secara bertahap dengan konfigurasi string yang berbeda (IC40, IC59, IC79, IC86). Tiap musim memiliki efisiensi geometri dan waktu henti (*downtime*) detektor yang berbeda. Menggunakan hari kalender tanpa bobot *livetime* akan mendistorsi laju latar belakang dan merusak perhitungan ekspektasi Poisson $\mu_b$.
2. **Apa yang dimaksud dengan parameter 'signalness' pada katalog ICECAT-1?**
   * *Jawaban:* *Signalness* adalah rasio kerapatan fluks astrofisika terduga terhadap total fluks (astrofisika + atmosfer) pada energi dan deklinasi event tersebut:
     $$s(E, \delta) = \frac{\Phi_{\text{astro}}(E, \delta)}{\Phi_{\text{astro}}(E, \delta) + \Phi_{\text{atm}}(E, \delta)}$$
     Nilai ini **bukan** probabilitas aposteriori bahwa alert tersebut berasal dari TXS 0506+056, melainkan probabilitas umum bahwa event tersebut berakar dari proses kosmik acak, bukan interaksi sinar kosmik di atmosfer Bumi.
3. **Mengapa radius penampung $r \le 5{,}0^\circ$ dipilih untuk TXS 0506+056?**
   * *Jawaban:* Resolusi sudut median event muon track IceCube pada energi TeV berkisar antara $0{,}5^\circ - 1{,}5^\circ$, namun fungsi sebaran titiknya (*Point Spread Function / PSF*) memiliki ekor lebar. Radius $5{,}0^\circ$ merupakan batas standar yang menangkap $\sim 99\%$ event sinyal tanpa menelan latar belakang atmosfer yang berlebihan.
