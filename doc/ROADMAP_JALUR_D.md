# 📘 ROADMAP JALUR D1: TEORI, SAINS, & STRATEGI PEMBELAJARAN
### Astronomi Multi-Messenger: Katalog Alert ICECAT-1 & Cross-Match Sinar-Gamma
**Tema:** Hadiah Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Mata Kuliah:** Fisika Partikel (UAS) | **Kelompok:** D3 (Spesialisasi Jalur D1)  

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

    Lepton --> Neutrino["Neutrino Astrofisika (E_ν ~ 100 TeV - PeV)\nDeteksi IceCube via Muon Track"]:::outputNu
    Gamma --> EM["Sinar Gamma Energi Tinggi (GeV - TeV)\nDeteksi Teleskop Fermi-LAT & MAGIC"]:::outputGamma
```

### 1.1 Mengapa Neutrino dan Blazar?
Neutrino adalah pembawa informasi kosmik paling murni di alam semesta:
- **Netral secara elektrik:** Tidak dibelokkan oleh medan magnet antarbintang atau intergalaktik, sehingga arah kedatangannya menunjuk lurus langsung ke sumber asal (*pointing directly to source*).
- **Interaksi sangat lemah ($\sigma \sim 10^{-35} - 10^{-33}\text{ cm}^2$):** Tidak diserap oleh debu, gas padat, atau radiasi latar kosmik, mampu menembus inti galaksi paling rapat.

**Blazar (Subkelas AGN):**  
Inti galaksi aktif dengan lubang hitam supermasif yang memuntahkan jet plasma relativistik mengarah tepat ke garis pandang Bumi. Jet ini merupakan akselerator alami partikel hadronik hingga energi ultra-tinggi ($E \gtrsim 10^{15}\text{ eV}$).

### 1.2 Mekanisme Produksi Fotohadronik ($p\gamma$)
Di dalam jet relativistik blazar, proton dipercepat ke energi ultra-tinggi dan menabrak foton radiasi target ($p\gamma$ interaction):
$$p + \gamma \to \Delta^+ \to \begin{cases} 
n + \pi^+ & (1) \\ 
p + \pi^0 & (2) 
\end{cases}$$

Rantai peluruhan pion:
1. **Pion bermuatan ($\pi^+$):**
   $$\pi^+ \to \mu^+ + \nu_\mu \to (e^+ + \nu_e + \bar{\nu}_\mu) + \nu_\mu$$
   Menghasilkan **neutrino berenergi tinggi** dengan perbandingan flavor awal $\nu_e : \nu_\mu : \nu_\tau \approx 1 : 2 : 0$ (setelah osilasi kosmik menjadi $\approx 1 : 1 : 1$ di Bumi).
2. **Pion netral ($\pi^0$):**
   $$\pi^0 \to \gamma + \gamma$$
   Menghasilkan **sinar-gamma energi tinggi**.

Inilah dasar ilmiah mengapa astronomi neutrino wajib digabungkan dengan observatorium sinar-gamma (**Fermi-LAT**): produksi neutrino selalu diiringi produksi foton gamma hadronik!

---

## 2. Metodologi Sub-Jalur D1: Katalog Alert ICECAT-1 & Cross-Match

```mermaid
flowchart TD
    classDef startNode fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef processNode fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;
    classDef decisionNode fill:#e65100,stroke:#ff9800,stroke-width:2px,color:#ffffff;
    classDef endNode fill:#1b5e20,stroke:#4caf50,stroke-width:2px,color:#ffffff;

    Start["348 Peristiwa Track Alert ICECAT-1\n(Posisi, r90, log10(Ereco), Signalness)"]:::startNode --> Audit["Audit Kualitas & Verifikasi Kolom (G0/G1)"]:::processNode
    Audit --> Plots["4 Grafik Distribusi Wajib:\n1. Energi\n2. Signalness\n3. Luas Error Area\n4. Lintang Galaktik"]:::processNode

    Plots --> PreReg["Pra-Registrasi: Pemilihan Katalog Fermi-LAT 4FGL-DR4\nKelas Sumber: BLL, FSRQ, BCU"]:::decisionNode

    PreReg --> CrossMatch["Perhitungan Jarak Sudut Geosentris (psi_ij <= r90)\nHitung Nilai Teramati N_cocok"]:::processNode

    CrossMatch --> MC["Simulasi Monte Carlo RA Scrambling (M >= 1000)\nKonservasi Deklinasi & Kontur Error"]:::processNode

    MC --> Pval["Konstruksi Distribusi Null & Perhitungan p-value Empiris"]:::processNode
    Pval --> Adv["Analisis Lanjutan [L]:\n1. Pembobotan Signalness\n2. Sub-sampel Flux-Cuts & Trial Factor"]:::processNode

    Adv --> QA["Validasi Ilmiah vs Abbasi et al. ApJS 2023\n& Replikasi Silang dengan Kelompok D1"]:::endNode
```

---

## 3. Kompilasi Lengkap Pertanyaan Wajib Panduan Proyek & Kunci Jawaban

Sesuai ketentuan resmi Panduan Proyek Bab 10, Bab 11, dan Lampiran Evaluasi, terdapat **2 kelompok pertanyaan wajib** yang harus dijawab di dalam laporan dan dikuasai saat ujian mini-simposium:

### 3.1 Pertanyaan Wajib untuk SEMUA Kelompok (Panduan Bab 9.1)
> **Teks Resmi Panduan:**  
> *"Informasi apa yang hilang karena respons detektor dirilis dalam bentuk terbinning, dan bagaimana kehilangan itu tampak pada hasil kelompok kami?"*  
> *(Petunjuk: Tunjukkan dalam analisis Anda satu tempat konkret di mana pilihan binning atau penyederhanaan model mengubah angka, dan ukur seberapa besar perubahannya).*

* **Penjelasan & Jawaban Ilmiah Tim:**
  1. **Informasi yang Hilang:** Rilis data publik IceCube menyederhanakan fungsi persebaran titik spasial kontinu (*Point Spread Function* / PSF $\mathcal{P}(\psi)$) dan resolusi energi kontinu menjadi nilai diskret terbinning: kontur radius tunggal ($r_{50}$ atau $r_{90}$) dan bin energi lebar. Informasi bentuk elips presisi (*asymmetric error ellipse*) serta gradien rapat probabilitas kontinu dari pusat menuju tepi kontur menjadi hilang.
  2. **Dampak Konkret pada Hasil Kelompok D1:**
     - Pada analisis *cross-match*, hilangnya fungsi probabilitas kontinu memaksa kita menerapkan ambang batas biner tajam (*hard step-function cut*): sumber gamma yang berjarak $0{,}99 \times r_{90}$ dihitung berbobot $1$ (cocok sempurna), sedangkan sumber pada jarak $1{,}01 \times r_{90}$ dihitung berbobot $0$ (tidak cocok sama sekali).
     - Akibatnya, angka $N_{\text{cocok}}^{\text{obs}}$ menjadi sangat rentan terhadap fluktuasi diskret di batas kontur. Jika kita mengganti radius lingkaran simetris $r_{90}$ dengan aproksimasi elips kontur asli ($a \times b$), nilai $N_{\text{cocok}}$ dapat bergeser sekitar $\approx 5\% - 10\%$. Ketiadaan PSF kontinu juga menghilangkan bobot kedekatan sudut (*angular proximity weighting*) pada perhitungan $p$-value.

---

### 3.2 Tiga Pertanyaan Wajib Khusus Sub-Jalur D1 (Panduan Bab 9.5)

#### ❓ Pertanyaan D1.1:
> *"Mengapa daerah kesalahan yang luas membuat cross-match mudah 'berhasil' secara kebetulan?"*

* **Penjelasan & Jawaban Ilmiah Tim:**
  Probabilitas kebetulan acak menemukan minimal satu sumber katalog di dalam daerah ketidakpastian sudut berbanding lurus dengan luas sudut padat ($\Omega \approx \pi r_{\text{err}}^2$) dikalikan dengan kerapatan spasial sumber di bola langit ($\rho = N_{\text{sumber}} / 4\pi$).
  - Pada katalog Fermi-LAT 4FGL yang memuat ribuan blazar aktif, kerapatan sumber rata-rata mencapai $\rho \approx 0{,}1 - 0{,}2\text{ sumber/deg}^2$.
  - Jika sebuah alert neutrino memiliki resolusi sudut yang buruk sehingga daerah kesalahannya melebar hingga $\Omega \sim 5 - 10\text{ deg}^2$, nilai harapan kecocokan acak murni menjadi $\mu = \rho \Omega \approx 1 - 2\text{ sumber}$.
  - Artinya, di dalam lingkaran galat selebar itu, hampir pasti ditemukan blazar gamma secara kebetulan murni (*pure coincidence*), tanpa perlu ada relasi fisik astrofisika sama sekali. Inilah mengapa pengujian signifikansi wajib dibandingkan terhadap simulasi pengacakan (*scrambling*).

#### ❓ Pertanyaan D1.2:
> *"Berapa banyak katalog dan seleksi yang Anda coba, dan bagaimana itu memengaruhi interpretasi p-value?"*

* **Penjelasan & Jawaban Ilmiah Tim:**
  - **Kepatuhan Pra-Registrasi:** Tim kami menguji **tepat 1 katalog** (Fermi-LAT 4FGL-DR4) dengan **1 aturan seleksi primer** (blazar aktif: `bll`, `fsrq`, `bcu`) dan 1 ambang batas kontur sudut ($r_{90}$) yang telah dibekukan di [`logs/rencana_analisis.md`](../logs/rencana_analisis.md) sebelum data dibuka (*unblinded*).
  - **Dampaknya pada $p$-value:** Karena hanya 1 hipotesis primer yang diuji, nilai $p$-value empiris yang kami laporkan murni bebas dari bias pemilihan (*look-elsewhere effect* / *p-hacking*) dan tidak memerlukan penalti *trial factor* tambahan.
  - **Transparansi Analisis Lanjutan [L]:** Ketika kami mengeksplorasi seleksi tambahan (misal membatasi hanya pada kuartil teratas fluks sinar-gamma $F_\gamma$), kami secara jujur melaporkan penalti *trial factor* ($p_{\text{post}} \approx 1 - (1 - p_{\text{lokal}})^k$ dengan $k$ jumlah variasi pemotongan) agar interpretasi signifikansi tetap objektif dan tidak optimis semu.

#### ❓ Pertanyaan D1.3:
> *"Apa arti signalness, dan mengapa ia bukan probabilitas bahwa sebuah alert berasal dari sumber tertentu?"*

* **Penjelasan & Jawaban Ilmiah Tim:**
  - **Definisi Fisis:** Nilai *signalness* ($S$) didefinisikan secara ketat sebagai rasio ekspektasi fluks:
    $$S = \frac{d\Phi_{\text{astro}} / dE}{d\Phi_{\text{astro}} / dE + d\Phi_{\text{atm}} / dE}$$
    pada energi deposit dan deklinasi tertentu dari event yang terdeteksi.
  - **Mengapa bukan probabilitas sumber tertentu?** *Signalness* hanya menyatakan peluang bahwa neutrino tersebut berakar dari **fluks astrofisika difus global** alam semesta dibandingkan neutrino latar atmosferik (hasil interaksi sinar kosmik di atmosfer Bumi). Nilai *signalness* sama sekali tidak memuat informasi arah koordinat tertentu, tidak membedakan apakah sumbernya blazar TXS 0506+056, NGC 1068, atau galaksi lain, dan tidak menyatakan probabilitas kepemilikan oleh sumber titik manapun. Menghubungkan alert dengan sumber tertentu mutlak memerlukan korelasi posisi spasial independen dan pengujian statistik hipotesis.
