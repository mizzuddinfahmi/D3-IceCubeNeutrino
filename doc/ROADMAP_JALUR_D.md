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

## 3. Jawaban 3 Pertanyaan Wajib Jalur D1 (Simulasi Ujian Lisan 15 Menit)

### Pertanyaan 1: Mengapa daerah kesalahan yang luas membuat cross-match mudah "berhasil" secara kebetulan?
* **Penjelasan:** Luas daerah ketidakpastian sudut rekontruksi muon berorde derajat persegi ($\Omega \approx \pi r_{\text{err}}^2$). Di sisi lain, katalog sinar-gamma Fermi 4FGL memuat ribuan blazar yang tersebar di bola langit. Nilai ekspektasi kebetulan acak adalah $\mu = \rho_{\text{blazar}} \times \Omega$. Jika $\Omega$ cukup besar, $\mu \ge 1$, artinya di dalam daerah kesalahan alert hampir pasti terdapat minimal 1 sumber blazar secara kebetulan murni, tanpa ada korelasi fisis sama sekali.

### Pertanyaan 2: Berapa banyak katalog dan seleksi yang Anda coba, dan bagaimana itu memengaruhi interpretasi p-value?
* **Penjelasan:** Kelompok D3 mengunci **tepat 1 katalog** (Fermi-LAT 4FGL-DR4) dengan **1 aturan seleksi primer** (blazar aktif) sebelum melihat data (*pra-registrasi*). Jika seorang peneliti mencoba 10 katalog berbeda atau mencoba berbagai variasi batas fluks lalu hanya melaporkan yang menghasilkan kecocokan terbanyak, peneliti tersebut telah melakukan *p-hacking* (*look-elsewhere effect*). Nilai $p$-value yang dilaporkan menjadi terlalu optimis semu jika tidak dikoreksi dengan faktor penalti uji coba (*trial factor*).

### Pertanyaan 3: Apa arti signalness, dan mengapa ia bukan probabilitas bahwa sebuah alert berasal dari sumber tertentu?
* **Penjelasan:** *Signalness* adalah estimasi rasio $d\Phi_{\text{astro}} / (d\Phi_{\text{astro}} + d\Phi_{\text{atm}})$ pada energi dan deklinasi event tersebut. *Signalness* hanya menyatakan seberapa besar kemungkinan peristiwa tersebut berasal dari **fluks astrofisika difus global** (bukan neutrino atmosferik Bumi). Nilai *signalness* sama sekali tidak membawa informasi arah sumber titik individual tertentu. Sebuah alert dengan *signalness* 80% tetap bisa berasal dari titik kosong di langit jika tidak ada koinsidensi spasial dan temporal independen.
