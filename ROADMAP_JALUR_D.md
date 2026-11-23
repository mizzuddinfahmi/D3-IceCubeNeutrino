# 📘 ROADMAP JALUR D: TEORI, SAINS, & STRATEGI PEMBELAJARAN
### Astronomi Multi-Messenger & Analisis Domain Waktu (D1: ICECAT-1 + D2: TXS 0506+056)
**Tema:** Hadiah Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Mata Kuliah:** Fisika Partikel (UAS) | **Kelompok:** D3  

---

## 1. Fondasi Fisika: Neutrino Astrofisika & Blazar

```mermaid
flowchart LR
    classDef sourceNode fill:#311b92,stroke:#7e57c2,stroke-width:2px,color:#ffffff;
    classDef intermediate fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;
    classDef mesonChannel fill:#e65100,stroke:#ff9800,stroke-width:2px,color:#ffffff;
    classDef leptonNode fill:#0d47a1,stroke:#42a5f5,stroke-width:2px,color:#ffffff;
    classDef outputNu fill:#1b5e20,stroke:#66bb6a,stroke-width:2px,color:#ffffff;
    classDef outputGamma fill:#b71c1c,stroke:#ef5350,stroke-width:2px,color:#ffffff;

    p["Proton Energi Ultra-Tinggi (E_p ~ PeV)"]:::sourceNode -->|Tumbukan foton radiasi target| Delta["Resonansi Delta (Δ⁺)"]:::intermediate
    Delta --> Channel1["Kanal 1: n + π⁺ (Pion Bermuatan)"]:::mesonChannel
    Delta --> Channel2["Kanal 2: p + π⁰ (Pion Netral)"]:::mesonChannel
    
    Channel1 --> Muon["μ⁺ + ν_μ"]:::leptonNode
    Muon --> Lepton["e⁺ + ν_e + ν̄_μ"]:::leptonNode
    Channel2 --> Gamma["Radiasi Sinar Gamma (γ + γ)"]:::outputGamma

    Lepton --> Neutrino["Neutrino Astrofisika (E_ν ~ 100 TeV - PeV)<br>Deteksi IceCube via Muon Track"]:::outputNu
    Gamma --> EM["Sinar Gamma Energi Tinggi (GeV - TeV)<br>Deteksi Teleskop Fermi-LAT & MAGIC"]:::outputGamma
```

### 1.1 Mengapa Neutrino dan Blazar?
Neutrino adalah pembawa informasi kosmik paling murni di alam semesta:
- **Netral secara elektrik:** Tidak dibelokkan oleh medan magnet antarbintang atau intergalaktik, sehingga arah kedatangannya menunjuk lurus langsung ke sumber asal (*pointing directly to source*).
- **Interaksi sangat lemah ($\sigma \sim 10^{-35} - 10^{-33}\text{ cm}^2$):** Tidak diserap oleh debu, gas padat, atau radiasi latar kosmik, mampu menembus inti galaksi paling rapat.

**Blazar TXS 0506+056:**  
Sebuah *Active Galactic Nucleus* (AGN) dengan lubang hitam supermasif di pusatnya yang memuntahkan jet plasma relativistik mengarah tepat ke garis pandang Bumi.

### 1.2 Mekanisme Produksi Fotohadronik ($p\gamma$)
Di dalam jet relativistik blazar, proton dipercepat ke energi ultra-tinggi ($E_p \sim \text{PeV}$) dan menabrak foton radiasi target ($p\gamma$ interaction):
$$p + \gamma \to \Delta^+ \to \begin{cases} 
n + \pi^+ & (1) \\ 
p + \pi^0 & (2) 
\end{cases}$$

Rantai peluruhan pion:
1. **Pion bermuatan ($\pi^+$):**
   $$\pi^+ \to \mu^+ + \nu_\mu \to (e^+ + \nu_e + \bar{\nu}_\mu) + \nu_\mu$$
   Menghasilkan **neutrino berenergi tinggi** dengan perbandingan flavor awal $\nu_e : \nu_\mu : \nu_\tau \approx 1 : 2 : 0$ (setelah osilasi jarak kosmik menjadi $\approx 1 : 1 : 1$ di detektor IceCube).
2. **Pion netral ($\pi^0$):**
   $$\pi^0 \to \gamma + \gamma$$
   Menghasilkan **sinar gamma energi tinggi (GeV–TeV)**.

> **Poin Kunci Multi-Messenger:** Produksi neutrino dan sinar gamma terikat pada akselerasi hadronik yang sama. Flare neutrino diharapkan berkorelasi temporal dengan flare elektromagnetik!

---

## 2. Metodologi Statistik Domain Waktu (D2)

### 2.1 Mengapa Analisis Time-Dependent?
Pada analisis *time-integrated* (Jalur A), event dikumpulkan selama 10 tahun penuh. Jika sebuah sumber memancarkan neutrino dalam letupan singkat (misalnya selama ~150 hari), sinyal tersebut akan tenggelam dalam laju latar belakang atmosfer yang terakumulasi selama 10 tahun.  
Analisis *time-dependent* membatasi jendela waktu, sehingga rasio sinyal terhadap latar belakang ($S/B$) meningkat secara drastis pada saat flare terjadi.

### 2.2 Probabilitas Poisson Jendela Waktu
Untuk suatu jendela waktu $[t_0, t_0 + \Delta t]$:
- Ekspektasi jumlah latar belakang:
  $$\mu_b = R_{\text{bkg}} \times \Delta t_{\text{eff}}$$
  dengan $R_{\text{bkg}}$ adalah laju event latar belakang lokal dan $\Delta t_{\text{eff}}$ adalah livetime efektif detektor dalam jendela tersebut.
- Jika teramati sejumlah $k$ event, probabilitas Poisson untuk mengamati $\ge k$ event murni dari fluktuasi latar belakang adalah:
  $$P(N \ge k \mid \mu_b) = 1 - \sum_{n=0}^{k-1} \frac{\mu_b^n e^{-\mu_b}}{n!}$$
- Jendela optimal $(t_0^{\text{best}}, \Delta t^{\text{best}})$ adalah jendela yang memberikan $p$-value lokal minimum ($p_{\text{lokal, min}}$).

### 2.3 Efek Pencarian (*Look-Elsewhere Effect*) & In-Season Scrambling
Karena kita memindai ratusan kombinasi $(t_0, \Delta t)$, kita pasti akan menemukan satu jendela dengan nilai $p$ yang sangat kecil hanya karena kebetulan (*trial factor*).

**Metode In-Season Time Scrambling:**
1. Pertahankan koordinat posisi $(\alpha, \delta)$ dan energi event.
2. Acak waktu kedatangan (MJD) event **hanya di dalam musim observasi yang sama** (agar variasi musiman detektor dan livetime tidak rusak).
3. Jalankan algoritma pemindaian jendela waktu pada data teracak tersebut dan catat $p_{\min}^{\text{scrambled}}$.
4. Ulangi sebanyak $M \ge 1000$ kali untuk membentuk distribusi $H_0$.
5. Hitung signifikansi *post-trial*:
   $$p_{\text{post-trial}} = \frac{\sum I(p_{\min}^{\text{scrambled}} \le p_{\text{lokal, min}}) + 1}{M + 1}$$
6. Konversi ke signifikansi standar deviasi Gauss ($\sigma$):
   $$Z = \Phi^{-1}(1 - p_{\text{post-trial}})$$

### 2.4 Metrik Pemisahan Sudut (*Angular Separation*)
Dalam koordinat bola langit ekuator $(\alpha, \delta)$, jarak sudut $\psi$ antara dua titik $(\alpha_1, \delta_1)$ dan $(\alpha_2, \delta_2)$ dihitung menggunakan hukum cosinus bola:
$$\cos\psi = \sin\delta_1 \sin\delta_2 + \cos\delta_1 \cos\delta_2 \cos(\alpha_1 - \alpha_2)$$
$$\psi = \arccos\left(\text{clip}(\cos\psi, -1{,}0, 1{,}0)\right)$$

Fungsi numerik ini (`angsep` pada `src/utils.py`) memegang peran sentral ganda pada analisis Jalur D:
1. **D2 (Pemfilteran Spasial TXS 0506+056):** Menyeleksi event-event neutrino yang jatuh di dalam kerucut spasial pra-registrasi $r_{\text{cut}} = 5{,}0^\circ$ dari koordinat sumber $(\alpha_0, \delta_0) = (77{,}358^\circ, +5{,}693^\circ)$.
2. **D1 (Pencocokan Spasial Alert ICECAT-1):** Menguji apakah sumber katalog eksternal berada di dalam kontur ketidakpastian alert: $\psi_{ij} \le r_{\text{err}, i}$.

---

## 3. Konsep Alert & ICECAT-1 (D1)

### 3.1 Real-Time Alert System
Detektor IceCube menyaring event track emas (*Gold*, probabilitas astrofisika $>50\%$) dan perunggu (*Bronze*, probabilitas astrofisika $>30\%$) secara otomatis dalam hitungan menit dan menyiarkannya via GCN (*Gamma-ray Coordinates Network*).

### 3.2 Arti Sejati Signalness & Formulasi Matematis
*Signalness* ($s$) sering disalahartikan sebagai probabilitas *aposteriori* Bayesian bahwa suatu event dipancarkan oleh objek blazar tertentu. Secara matematis, IceCube mendefinisikan *signalness* sebagai rasio kerapatan fluks terduga astrofisika difus terhadap total fluks (astrofisika + latar belakang atmosfer muon & neutrino atmosfer) pada energi terekonstruksi $E$ dan deklinasi $\delta$:
$$s(E, \delta) = \frac{\Phi_{\text{astro}}(E, \delta)}{\Phi_{\text{astro}}(E, \delta) + \Phi_{\text{atm}}(E, \delta)}$$

- Kategori **Gold Tracks**: $s \ge 0{,}50$ (peluang asal astrofisika rata-rata $> 50\%$).
- Kategori **Bronze Tracks**: $0{,}30 \le s < 0{,}50$ (peluang asal astrofisika rata-rata $> 30\%$).

> **Poin Kritis Ujian & Laporan:** Nilai $s = 0{,}65$ **bukan** berarti probabilitas 65% event tersebut berasal dari TXS 0506+056! Nilai itu hanya menyatakan bahwa dari populasi event dengan energi dan sudut datang serupa di langit, 65% diharapkan berakar dari fenomena astrofisika kosmik acak, bukan interaksi sinar kosmik di atmosfer Bumi.

### 3.3 Randomisasi Spasial RA (D1 Cross-Match)
Untuk menguji apakah $N_{\text{cocok}}^{\text{obs}}$ (jumlah alert yang cocok dengan katalog sumber) signifikan:
- Acak koordinat Right Ascension (RA) alert secara seragam di $[0, 360^\circ)$.
- Pertahankan deklinasi ($\delta$) dan ukuran daerah kesalahan (*error region*).
- Hitung p-value dari distribusi $N_{\text{cocok}}^{\text{scrambled}}$ ($M \ge 1000$ kali).

### 3.4 Katalog Pembanding Eksternal: Fermi-LAT 4FGL-DR4
Untuk melakukan uji korelasi spasial (D1), kita memerlukan katalog sumber foton energi tinggi yang independen dan pra-teregistrasi:
- **Katalog:** *Fourth Fermi-LAT Source Catalog, Data Release 4* (4FGL-DR4 / rilis HEASARC).
- **Cakupan & Instrumen:** Seluruh langit (*all-sky survey*), energi 50 MeV – 1 TeV dari teleskop satelit Fermi Large Area Telescope selama $\ge 14$ tahun pengamatan.
- **Kelas Sumber Terpilih:**
  - `bll`: BL Lacertae objects (kelas yang sama dengan TXS 0506+056).
  - `fsrq`: Flat Spectrum Radio Quasars.
  - `bcu`: Blazar Candidates of Uncertain type.
- **Alasan Pemilihan Fisis:** Skenario produksi fotohadronik ($p\gamma$) memprediksi bahwa pemancar neutrino energi tinggi PeV wajib memancarkan radiasi sinar gamma GeV–TeV simultan via kanal peluruhan $\pi^0 \to \gamma\gamma$. Menguji korelasi spasial alert ICECAT-1 dengan 4FGL menguji secara langsung hipotesis apakah blazar merupakan populasi utama sumber neutrino energi tinggi.

---

## 4. Dua Jenis Randomisasi dalam Jalur D

| Aspek | D1: ICECAT-1 Cross-match | D2: TXS 0506+056 Temporal Flare |
|---|---|---|
| **Variabel yang Diacak** | Right Ascension ($\alpha$) | Waktu kedatangan (MJD) |
| **Variabel yang Dipertahankan** | Deklinasi ($\delta$), error region, energi | Koordinat ($\alpha, \delta$), galat sudut, musim |
| **Domain Pengacakan** | Spasial bola langit $[0, 360^\circ)$ | Temporal **di dalam masing-masing musim** |
| **Tujuan Ilmiah** | Menguji kebetulan korelasi spasial | Menguji kebetulan pengelompokan temporal |

---

## 5. Panduan Menjawab Pertanyaan Wajib Panduan

### 5.1 Pertanyaan Wajib Semua Jalur (Bab 9.1)
* *Pertanyaan:* Informasi apa yang hilang karena respons detektor dirilis dalam bentuk terbinning, dan bagaimana kehilangan itu tampak pada hasil kami?
* *Arah Jawaban:* Rilis data publik menyediakan luas efektif $A_{\text{eff}}$ dan resolusi sudut yang di-bin secara kasar per rentang energi dan deklinasi (misalnya hanya beberapa bin deklinasi). Akibatnya, bobot energi per event individual tidak seakurat simulasi internal penuh Monte Carlo IceCube, menghasilkan nilai test statistic ($TS$) atau signifikansi yang lebih konservatif/rendah.

### 5.2 Pertanyaan Wajib Jalur D (Bab 9.5)
1. **Mengapa pemilihan jendela setelah melihat data merupakan bentuk trial?**  
   *Jawaban:* Memilih rentang waktu flare setelah melihat penumpukan data (*a posteriori*) sama saja dengan memindai seluruh kemungkinan waktu tanpa koreksi statistik, yang membiaskan signifikansi menjadi terlalu optimis semu jika tidak dikoreksi *trial factor*.
2. **Mengapa analisis time-dependent lebih sensitif untuk sumber yang berkilat, dan mengapa pengacakan waktu harus dilakukan di dalam musim?**  
   *Jawaban:* Karena rasio sinyal terhadap latar ($S/B$) maksimal saat jendela dipersempit di sekitar flare. Pengacakan wajib di dalam musim karena konfigurasi string detektor (IC40, IC59, IC79, IC86) dan efisiensi deteksi berbeda drastis antar musim; mengacak lintas musim akan merusak struktur laju detektor nyata.
3. **Apa yang dapat dan tidak dapat dikatakan tentang hubungan neutrino dengan kilatan gamma dari satu sumber saja?**  
   *Jawaban:* Kita dapat menyatakan adanya korelasi spasial dan temporal yang kuat secara statistik konsisten dengan model fotohadronik. Namun, kita tidak dapat membuktikan secara mutlak bahwa seluruh emisi gamma berasal dari proses hadronik murni (karena proses leptonik seperti *Synchrotron Self-Compton* juga menghasilkan sinar gamma tanpa neutrino).
4. **Mengapa daerah kesalahan yang luas membuat cross-match mudah "berhasil" secara kebetulan (D1)?**  
   *Jawaban:* Karena semakin besar luas area pencarian di bola langit, semakin tinggi peluang acak bahwa sebuah sumber katalog latar belakang berada di dalam batas toleransi tersebut tanpa adanya keterkaitan fisis nyata.

## 6. Diagram Alur Roadmap 4 Minggu & Kriteria Gerbang Mutu

```mermaid
flowchart TD
    classDef weekBox fill:#263238,stroke:#90a4ae,stroke-width:2px,color:#ffffff;
    classDef stepBox fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef gateBox fill:#ff6f00,stroke:#ffa000,stroke-width:2px,color:#ffffff;

    subgraph W1["MINGGU 1: Fondasi & Kualitas Data"]
        direction TB
        M1_A["Audit Data 6 Musim TXS & ICECAT-1"]:::stepBox --> M1_B["Verifikasi Checksum SHA-256"]:::stepBox
        M1_B --> M1_C["3 Gambar Awal (Histogram E, Mollweide, MJD)"]:::stepBox
        M1_C --> G0_G1["Gerbang G0 & G1: Lulus Validasi Fasa Data"]:::gateBox
    end

    subgraph W2["MINGGU 2: Pipeline End-to-End"]
        direction TB
        M2_A["Normalisasi Livetime & Background Rate"]:::stepBox --> M2_B["Algoritma Window Scan [t0, Δt] Poisson"]:::stepBox
        M2_B --> M2_C["Cross-match Spasial Alert D1"]:::stepBox
        M2_C --> G2["Gerbang G2: Lulus Uji Null Test (Data Acak)"]:::gateBox
    end

    subgraph W3["MINGGU 3: Analisis Penuh & Code Freeze"]
        direction TB
        M3_A["In-Season Time Scrambling (M >= 1000)"]:::stepBox --> M3_B["Koreksi Trial Factor & Perhitungan Signifikansi σ"]:::stepBox
        M3_B --> M3_C["Validasi Benchmark vs Science 2018 (Fig S4/S5)"]:::stepBox
        M3_C --> G3["Gerbang G3: Code Freeze v1.0 & Notebook Bersih"]:::gateBox
    end

    subgraph W4["MINGGU 4: Replikasi & Laporan Akhir"]
        direction TB
        M4_A["Replikasi Silang dengan Kelompok Mitra"]:::stepBox --> M4_B["Penyusunan Laporan Akhir (A4, TNR 12, Spasi 1.5)"]:::stepBox
        M4_B --> M4_C["Penyusunan Poster Ilmiah A1 Potret"]:::stepBox
        M4_C --> G4["Gerbang G4: Pengumpulan Akhir & Simposium"]:::gateBox
    end

    W1 --> W2
    W2 --> W3
    W3 --> W4
```

---

## 7. Matriks Penguasaan Konsep Seluruh Anggota

Meskipun setiap personil memiliki fokus operasional, seluruh anggota wajib menguasai konsep dasar:

| Konsep Kunci | Pemahaman Konseptual | Kemampuan Mengoperasikan | Spesialis Teknis |
|---|:---:|:---:|:---:|
| Struktur Data ICECAT-1 & 348 Alert | Semua | Semua | Anggota 2 |
| Cross-match & Boundary Effect | Semua | Semua | Anggota 2 & 4 |
| Signalness vs Probabilitas Sumber | Semua | Semua | Anggota 2 & 5 |
| TXS 0506+056 & Konteks Astrofisika | Semua | Semua | Anggota 3 & 5 |
| MJD & Livetime per Musim (IC40–86c) | Semua | Semua | Anggota 3 |
| Probabilitas Poisson & Window Scan | Semua | Semua | Anggota 3 & 4 |
| In-Season Time Scrambling ($M \ge 1000$) | Semua | Semua | Anggota 4 |
| Koreksi Trial Factor & Konversi $\sigma$ | Semua | Semua | Anggota 4 |
| Validasi vs Paper Science 2018 | Semua | Semua | Anggota 5 |
| Reproducibility & Traceability QA | Semua | Semua | Anggota 1 & 5 |

---

## 7. Simulasi Ujian Internal Tim (15 Menit)

Sebelum presentasi/simposium, seluruh anggota tim diuji dengan pertanyaan acak berikut:

### Kategori D1 (ICECAT-1)
1. *Apa itu cross-match dan mengapa penentuan epoch katalog harus seragam?*
2. *Apa yang dirandomisasi pada RA scrambling dan apa yang dipertahankan?*
3. *Mengapa signalness bukan probabilitas bahwa sebuah alert berasal dari blazar tertentu?*

### Kategori D2 (TXS 0506+056)
1. *Mengapa radius pencarian harus ditetapkan sebelum melihat data kumulatif?*
2. *Mengapa kita tidak boleh membagi total event dengan total hari kalender tanpa memperhatikan livetime musim?*
3. *Mengapa $p$-value lokal terkecil belum tentu membuktikan adanya flare nyata?*
4. *Mengapa time scrambling wajib dilakukan di dalam musim yang sama?*
5. *Apa perbedaan hasil antara analisis time-integrated dan time-dependent pada sumber yang berkilat?*
