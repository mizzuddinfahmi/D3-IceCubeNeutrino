# 📋 DOKUMEN PRA-REGISTRASI ANALISIS JALUR D1
### Proyek Akhir Mata Kuliah Fisika Partikel — Kelompok D3 (Spesialisasi D1)
**Tema:** Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Tugas Resmi:** Jalur D1 — Katalog Alert ICECAT-1 dan *Cross-Match* Sumber Astrofisika  
**Status Komitmen:** DIBEKUKAN (*FROZEN PRIOR TO UNBLINDING/INSPECTION*)  
**Tanggal Pengesahan:** 18 November 2026 (Diperbarui & Disesuaikan dengan Arahan Dosen: 23 November 2026)  
**Kepatuhan:** Memenuhi Panduan Proyek Resmi Bab 9.5 (Jalur D1 poin 1–6), Bab 10, serta Gerbang Mutu G1.

---

## 1. Pernyataan Integritas & Tujuan Pra-Registrasi
Dalam studi asosiasi spasial multi-messenger (*cross-matching* astronomi), memilih katalog ekstragalaktik pembanding atau mengubah kriteria seleksi setelah melihat letak koordinat alert (*a posteriori*) memunculkan bias pemilihan (*p-hacking*) dan melipatgandakan faktor *trial* tak terkoreksi.

Untuk menjamin kepatuhan ilmiah, ketertelusuran, dan integritas akademik penuh, seluruh katalog rujukan, aturan seleksi sumber, formulasi pencocokan spasial, serta prosedur pengacakan (*scrambling*) ditetapkan dan dikunci secara tertulis di dalam dokumen ini **sebelum** perhitungan inferensi statistik teramati dijalankan.

---

## 2. Pra-Registrasi Analisis Jalur D1

### 2.1 Katalog Sumber Sinar Gamma Terpilih (Pra-Registrasi Wajib)
- **Nama Katalog:** **Fermi-LAT 4FGL-DR4** (*Fourth Fermi-LAT Source Catalog, Data Release 4*)
- **Penyedia Data:** VizieR / HEASARC (Katalog `J/ApJS/247/33` / Fermi Science Support Center)
- **Epoch & Sistem Koordinat:** ICRS / J2000 (diselaraskan identik dengan sistem koordinat ICECAT-1)
- **Justifikasi Ilmiah:** 
  1. Fermi-LAT menyediakan survei sinar gamma energi tinggi (50 MeV – 1 TeV) mencakup seluruh bola langit (*all-sky*) dengan durasi pengamatan kontinu lebih dari 14 tahun yang tumpang tindih (*overlap*) penuh dengan era operasi katalog ICECAT-1 (2011–2021 pada makalah awal; diperbarui hingga Oktober 2023 pada rilis CSV resmi).
  2. Blazar pemancar neutrino diprediksi menghasilkan foton gamma hadronik energi tinggi melalui peluruhan pion netral $\pi^0 \to \gamma\gamma$.
  3. Format data 4FGL menyediakan posisi presisi tinggi dan elips ketidakpastian sudut yang terstandarisasi.

### 2.2 Aturan Seleksi Sumber (*Selection Rule*)
- **Kelas Sumber yang Dianalisis (Sampel Primer):** AGN dan Blazar (subkelas `bll` / BL Lacertae objects, `fsrq` / Flat Spectrum Radio Quasars, serta `bcu` / Blazar Candidates of Uncertain type).
- **Aturan Pencocokan Spasial (*Matching Rule*):**
  Sebuah sumber katalog $j$ dianggap cocok (*match*) dengan alert $i$ jika jarak pemisahan sudut $\psi_{ij}$ berada di dalam daerah kesalahan alert:
  $$\psi_{ij} \le r_{\text{err}, i}$$
  dengan:
  $$\cos\psi_{ij} = \sin\delta_i \sin\delta_j + \cos\delta_i \cos\delta_j \cos(\alpha_i - \alpha_j)$$
  dan $r_{\text{err}, i}$ adalah radius lingkaran ekivalen luas elips $90\%$ containment ($r_{90,i} = \sqrt{\sigma_{\alpha,\text{sky},i}\,\sigma_{\delta,i}}$) yang diturunkan dari batas kotak $90\%$ CL pada katalog ICECAT-1.
- **Kebijakan Multi-Match:**
  Jika satu alert memuat lebih dari satu sumber katalog 4FGL di dalam daerah kesalahannya, dihitung sebagai 1 alert terasosiasi (*unique matched alert*) untuk menghindari pembobotan semu pada metrik statistik utama $N_{\text{cocok}}^{\text{obs}}$.

### 2.3 Prosedur Pengujian Hipotesis Null ($H_0$) Melalui RA Scrambling
- **Metode Pengacakan:** Mengacak Asensio Rekta alert secara seragam:
  $$\alpha_i^{\text{scrambled}} \sim \text{Uniform}[0^\circ, 360^\circ)$$
  sebanyak $M \ge 1.000$ iterasi independen (dengan pengujian stabilitas hingga $M = 10.000$).
- **Konservasi Sifat Detektor:** Deklinasi ($\delta_i$) dan ukuran/bentuk daerah kesalahan ($r_{\text{err}, i}$) dipertahankan tetap untuk menjaga ketergantungan laju penerimaan detektor IceCube terhadap sudut zenit.
- **Perhitungan Nilai $p$-value Empiris:**
  $$p = \frac{1}{M} \sum_{m=1}^{M} \mathbb{I}\left(N_{\text{cocok}}^{(m)} \ge N_{\text{cocok}}^{\text{obs}}\right)$$

### 2.4 Analisis Lanjutan [L] (Fitur Lanjutan Panduan Poin 6)
1. **Pembobotan oleh Signalness:**
   Menghitung statistik uji terbobot:
   $$S_{\text{weighted}} = \sum_{i \in \text{matches}} \text{Signalness}_i$$
   dan membandingkan $S_{\text{weighted}}^{\text{obs}}$ terhadap distribusi scrambling.
2. **Sub-Sampel Sumber Terang (*Flux-Cuts*):**
   Membatasi pencocokan pada kuartil teratas fluks sinar gamma 4FGL ($F_\gamma > F_{\text{median}}$) dan melaporkan signifikansi dengan koreksi *trial factor* yang jujur atas jumlah seleksi yang diuji.

---

## 3. Tanda Tangan Komitmen Tim Peneliti
Kami yang bertanda tangan di bawah ini menyatakan bahwa seluruh parameter pra-registrasi di atas telah dikunci sebelum pengujian statistik data teramati dijalankan:

1. **Muhammad Izzuddin Fahmi (182221011)** — Koordinator Tim & Integrator D1
2. **Muhammad Azzam Rahmadani (182221041)** — Analis Data Primer ICECAT-1 & Astrometri
3. **Mochammad Adriansyah Al Rizki (182231047)** — Analis Statistik & Simulasi Scrambling
4. **Muhammad Salman Salim Barabud (182231057)** — Analis Fisika & Astrofisika Gamma
5. **Wanda Aisyah (182231021)** — Penjamin Mutu (QA) & Validasi Replikasi
