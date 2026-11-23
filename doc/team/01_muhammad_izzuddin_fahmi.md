# 👑 Panduan Spesialisasi & Rencana Kerja: Muhammad Izzuddin Fahmi
### Koordinator Tim & Integrator Analisis Jalur D1
**NIM:** 182221011 | **Peran Resmi:** Koordinator Kelompok D3  
**Fokus Spesialisasi:** Arsitektur Jalur D1, Manajemen Repositori Git, Integrasi Laporan LaTeX Modular, Pra-Registrasi, & Replikasi Silang dengan Kelompok D1.

---

## 🎯 1. Gambaran Umum Peran & Benang Merah Ilmiah
Sebagai Koordinator dan Integrator Jalur D1, tanggung jawab utama Anda adalah memimpin tim mengeksekusi penyelidikan ilmiah terhadap **Katalog Alert ICECAT-1 dan Cross-Match Sinar-Gamma Fermi-LAT**:

### Pertanyaan Ilmiah Kunci yang Anda Pegang:
> *"Apakah arah kedatangan peristiwa lintasan alert neutrino berenergi tinggi IceCube berkorelasi spasial dengan populasi blazar pemancar sinar-gamma secara signifikan, ataukah seluruh kecocokan spasial yang ditemukan dapat dijelaskan sebagai fluktuasi kebetulan acak murni?"*
- Menegakkan pra-registrasi katalog Fermi-LAT 4FGL sebelum *unblinding*.
- Menjamin seluruh metodologi bebas dari *look-elsewhere effect* dan *p-hacking*.
- Mengoordinasikan pertukaran replikasi independen dengan Kelompok D1 pada Gerbang G4.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Fondasi Infrastruktur & Pra-Registrasi (Gerbang G0 & G1)
- [x] Menginisialisasi repositori Git dan memastikan remote SSH `git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git` terhubung aktif.
- [x] Mengesahkan dan membekukan dokumen pra-registrasi [`logs/rencana_analisis.md`](../../logs/rencana_analisis.md) khusus Jalur D1.
- [ ] Menyelenggarakan rapat tim mingguan dan memverifikasi presensi serta catatan tugas di [`logs/log_kerja.md`](../../logs/log_kerja.md).
- [ ] Mempersiapkan kerangka naskah laporan modular [`doc/report/laporan.tex`](../report/laporan.tex) (A4, Times New Roman 12, spasi 1.5).

### 📅 MINGGU 2: Integrasi Pipeline End-to-End & Uji Coba Scrambling Awal (Gerbang G2)
- [ ] Mengawal integrasi data bersih ICECAT-1 (`icecat_clean.parquet`) dan kurasi katalog Fermi 4FGL (`fermi_4fgl_curated.parquet`).
- [ ] Mengawasi verifikasi algoritma *cross-match* spasial pada data uji (*null test*) untuk memastikan ketiadaan bias tepi.
- [ ] Menulis draf **Bab 1 (Pendahuluan)** pada `sections/01_pendahuluan.tex`.

### 📅 MINGGU 3: Eksekusi Monte Carlo Penuh & Pembekuan Kode (Gerbang G3)
- [ ] Memastikan eksekusi simulasi Monte Carlo pengacakan RA ($M \ge 1.000$ hingga $10.000$) selesai dan tercatat di `results/tables/hasil_d1_crossmatch.json`.
- [ ] Mengawal audit ketertelusuran angka (*traceability audit*): setiap angka di naskah laporan harus bersumber langsung dari hasil numerik.
- [ ] Menegakkan **Code Freeze (v1.0)**: menguji bahwa seluruh sel dari 7 notebook dapat dijalankan via *Restart & Run All* tanpa intervensi manual.
- [ ] Mengintegrasikan draf naskah laporan lengkap di `doc/report/`.

### 📅 MINGGU 4: Replikasi Silang dengan Kelompok D1 & Mini-Simposium (Gerbang G4)
- [ ] Menghubungi koordinator **Kelompok D1** untuk pertukaran repositori pada uji replikasi silang independen resmi.
- [ ] Mengisi Formulir Laporan Replikasi resmi (Lampiran E Panduan).
- [ ] Melakukan kompilasi akhir `laporan.tex` menjadi `laporan.pdf` (target ketat: 6–8 halaman isi).
- [ ] Mengoordinasikan pembuatan Poster Ilmiah ukuran A1 potret untuk mini-simposium kelas.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Pemahaman Jalur D1 (ICECAT-1 & Cross-Match)"]:::main --> B["Sistem Alert Waktu-Nyata IceCube\n- Aliran GFU Gold/Bronze, HESE, EHE\n- Arti sejati nilai Signalness"]:::sub
    A --> C["Kurasi Katalog Sinar-Gamma\n- Fermi-LAT 4FGL-DR4\n- Populasi Blazar: BLL, FSRQ, BCU"]:::sub
    
    B --> D["Metodologi Inferensi Statistik\n- Pemisahan Sudut geosentris\n- Pengacakan RA (Konservasi Deklinasi)\n- Perhitungan p-value empiris"]:::main
    C --> D

    D --> E["Integritas & Reproduksibilitas\n- Pra-registrasi sebelum Unblinding\n- Audit Angka di Laporan (LaTeX)\n- Replikasi Silang dengan Kelompok D1"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa pra-registrasi katalog sumber dan kriteria seleksi wajib dilakukan sebelum melihat data?**
   * *Jawaban:* Untuk mencegah *look-elsewhere effect* dan *p-hacking*. Jika kita memilih katalog atau memotong batas fluks setelah melihat posisi data (*a posteriori*), signifikansi statistik yang diperoleh akan terbiaskan menjadi terlalu optimis semu akibat pengujian hipotesis ganda tanpa koreksi *trial factor*.
2. **Apa keuntungan kelompok D3 dan kelompok D1 memiliki tugas yang sama?**
   * *Jawaban:* Memungkinkan pelaksanaan protokol *cross-replication* (Gerbang G4) secara langsung dan ideal: kedua kelompok menjalankan dataset yang sama secara independen untuk menguji apakah temuan numerik, $N_{\text{cocok}}$, dan $p$-value terbukti kokoh (*robust*) dan tidak bergantung pada variasi implementasi perangkat lunak lokal.
3. **Mengapa kelompok memilih format laporan LaTeX modular?**
   * *Jawaban:* Untuk memastikan kepatuhan 100% pada format resmi UNAIR, manajemen sitasi otomatis, penjaminan batas panjang artikel 6–8 halaman isi sesuai ketentuan Bab 10 Panduan Resmi, serta memungkinkan 4 anggota menulis bab masing-masing tanpa konflik Git.
