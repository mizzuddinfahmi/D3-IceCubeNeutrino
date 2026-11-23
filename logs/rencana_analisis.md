# 📋 DOKUMEN PRA-REGISTRASI ANALISIS JALUR D (D1 + D2)
### Proyek Akhir Mata Kuliah Fisika Partikel — Kelompok D3
**Tema:** Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Status Komitmen:** DIBEKUKAN (*FROZEN PRIOR TO UNBLINDING/INSPECTION*)  
**Tanggal Pengesahan:** 18 November 2026 (Diperbarui & Dilengkapi: 21 November 2026)  
**Kepatuhan:** Memenuhi Panduan Proyek Resmi Bab 9.5 (D1 poin 3 & D2 poin 1) serta Gerbang Mutu G1.

---

## 1. Pernyataan Integritas & Tujuan Pra-Registrasi
Dalam analisis data astrofisika partikel berstatistik rendah (*low-count regime*), pemilihan parameter seleksi dan penyesuaian hipotesis setelah melihat data (*a posteriori*) memunculkan bias seleksi (*look-elsewhere effect* / *p-hacking*) yang melipatgandakan faktor *trial* tak terkoreksi.

Untuk menjamin kepatuhan ilmiah dan integritas akademik, seluruh parameter batas, katalog rujukan, dan prosedur pengujian ditetapkan dan dikunci secara tertulis di dalam dokumen ini **sebelum** perhitungan inferensi statistik pada data teramati dijalankan.

---

## 2. Pra-Registrasi Sub-Jalur D1: Katalog Alert ICECAT-1 & Cross-Match

### 2.1 Katalog Sumber Sinar Gamma Terpilih
- **Nama Katalog:** **Fermi-LAT 4FGL-DR4** (*Fourth Fermi-LAT Source Catalog, Data Release 4*)
- **Penyedia Data:** HEASARC / VizieR (Katalog `J/ApJS/247/33` / rilis resmi Fermi Science Support Center)
- **Epoch & Sistem Koordinat:** ICRS / J2000 (diselaraskan identik dengan koordinat ICECAT-1)
- **Justifikasi Ilmiah:** 
  1. Fermi-LAT menyediakan survei sinar gamma energi tinggi (50 MeV – 1 TeV) mencakup seluruh bola langit (*all-sky*) dengan pengamatan kontinu lebih dari 14 tahun.
  2. Blazar pemancar neutrino diprediksi menghasilkan foton gamma hadronik energi tinggi melalui peluruhan pion netral $\pi^0 \to \gamma\gamma$.
  3. Format data 4FGL menyediakan posisi presisi tinggi dan semimayor galat sudut yang terstandarisasi.

### 2.2 Aturan Seleksi Sumber (*Selection Rule*)
- **Kelas Sumber yang Dianalisis:** AGN dan Blazar (subkelas `bll` / BL Lacertae objects, `fsrq` / Flat Spectrum Radio Quasars, serta `bcu` / Blazar Candidates of Uncertain type).
- **Aturan Pencocokan Spasial (*Matching Rule*):**
  Sebuah sumber katalog $j$ dianggap cocok (*match*) dengan alert $i$ jika jarak pemisahan sudut $\psi_{ij}$ berada di dalam daerah kesalahan alert:
  $$\psi_{ij} \le r_{\text{err}, i}$$
  dengan $\psi_{ij} = \arccos(\sin\delta_i \sin\delta_j + \cos\delta_i \cos\delta_j \cos(\alpha_i - \alpha_j))$ dan $r_{\text{err}, i}$ adalah radius kontur kesalahan sudut 90% containment ($r_{90}$) yang tercatat pada katalog ICECAT-1.
- **Kebijakan Multi-Match:**
  Jika satu alert memuat lebih dari satu sumber katalog 4FGL di dalam daerah kesalahannya, dihitung sebagai 1 alert terasosiasi (*unique matched alert*) untuk menghindari pembobotan ganda pada metrik utama $N_{\text{cocok}}^{\text{obs}}$.

### 2.3 Prosedur Pengujian Null ($H_0$)
- Mengacak Right Ascension ($\alpha \sim \text{Uniform}[0^\circ, 360^\circ)$) sebanyak $M = 1.000$ kali dengan mempertahankan deklinasi ($\delta$) dan ukuran daerah kesalahan ($r_{\text{err}}$).

---

## 3. Pra-Registrasi Sub-Jalur D2: Variabilitas Temporal TXS 0506+056

### 3.1 Objek & Koordinat Sumber Target
| Sumber Astrofisika | Tipe Objek | Asensio Rekta ($\alpha_0$) | Deklinasi ($\delta_0$) | Redshift ($z$) | Referensi |
|---|---|:---:|:---:|:---:|---|
| **TXS 0506+056** | BL Lac Blazar | $77{,}358^\circ$ ($77{,}36^\circ$) | $+5{,}693^\circ$ ($+5{,}69^\circ$) | $0{,}3365$ | *Science* 361, 147 (2018) |
| **IC170922A** | Alert Emas (GFU-Gold) | $77{,}43^\circ$ | $+5{,}79^\circ$ | — | ICECAT-1 (Entry \#180, MJD 58018) |

### 3.2 Radius Pencarian Spasial (*Search Radius*)
- **Radius Terpilih ($r_{\text{cut}}$):** **$5{,}0^\circ$**
- **Justifikasi Ilmiah:**
  1. Resolusi sudut median event muon track IceCube pada energi TeV berada pada orde $\sim 0{,}5^\circ - 1{,}5^\circ$, namun memiliki ekor sebaran (*PSF tail*) hingga beberapa derajat.
  2. Radius $5{,}0^\circ$ merupakan radius standar pra-registrasi yang diadopsi dalam analisis titik sumber IceCube untuk memastikan $\sim 99\%$ event sinyal potensial tertangkap tanpa mengalami *signal clipping*.
  3. **Uji Kepekaan Pasca-Kunci:** Sebagai analisis ketidakpastian sistematik (Notebook 05), radius akan diuji variasinya pada $4{,}0^\circ$ dan $6{,}0^\circ$, namun angka signifikansi primer **wajib** dilaporkan dari radius pra-registrasi $5{,}0^\circ$.

### 3.3 Batasan Grid Pemindaian Jendela Waktu (*Time Window Scan*)
- **Rentang Lebar Jendela ($\Delta t$):** $10\text{ hari} \le \Delta t \le 300\text{ hari}$
- **Rentang Waktu Observasi:** MJD 54567 (April 2008) hingga MJD 58057 (Oktober 2017) mencakup 6 musim (IC40 s.d. IC86c).
- **Langkah Pemindaian:** Berpusat pada waktu kedatangan event individual di sekitar TXS atau grid reguler $\le 5\text{ hari}$.

### 3.4 Metode Inferensi Primer & Pembanding Wajib
- **Inferensi Primer (Time-Dependent):** Probabilitas Poisson lokal $P(\ge k \mid \mu_b)$ pada jendela optimal dengan koreksi *trial factor* melalui $M = 1.000$ *in-season time scrambling*.
- **Inferensi Pembanding Wajib (Time-Integrated - Panduan Bab 9.5 D2 Poin 5):** Menghitung probabilitas Poisson kumulatif seluruh 9,5 tahun:
  $$P_{\text{time-int}}(\ge N_{\text{total}} \mid \mu_{b, \text{total}})$$
  untuk membuktikan secara kuantitatif apakah analisis *time-dependent* memiliki daya pisah (*discovery power*) yang jauh lebih tinggi daripada analisis *time-integrated*.

---

## 4. Tanda Tangan Komitmen Tim Peneliti
Kami yang bertanda tangan di bawah ini menyatakan bahwa parameter di atas telah dikunci sebelum pengujian statistik dijalankan:

1. **Muhammad Izzuddin Fahmi (182221011)** — Koordinator & Integrator D1+D2
2. **Muhammad Azzam Rahmadani (182221041)** — Analis Data D2 & Spesialis Livetime
3. **Mochammad Adriansyah Al Rizki (182231047)** — Analis Statistik Poisson & Scrambling
4. **Muhammad Salman Salim Barabud (182231057)** — Analis Fisika & QA
