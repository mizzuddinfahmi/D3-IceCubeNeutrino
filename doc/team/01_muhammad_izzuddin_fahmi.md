# 👑 Panduan Spesialisasi & Rencana Kerja: Muhammad Izzuddin Fahmi
### Koordinator Tim & Integrator Analisis Jalur D (D1 + D2)
**NIM:** 182221011 | **Peran Resmi:** Koordinator Kelompok  
**Fokus Spesialisasi:** Arsitektur Integrasi D1+D2, Manajemen Repositori Git, Integrasi Laporan LaTeX Tunggal, & Pengendalian Replikasi.

---

## 🎯 1. Gambaran Umum Peran & Benang Merah Ilmiah
Sebagai Koordinator dan Integrator, tanggung jawab utama Anda adalah memastikan bahwa **Sub-Jalur D1 (Alert ICECAT-1)** dan **Sub-Jalur D2 (Flare Temporal TXS 0506+056)** menyatu menjadi **satu narasi ilmiah yang utuh**, bukan dua tugas terpisah yang ditempelkan begitu saja.

### Pertanyaan Ilmiah Kunci yang Anda Pegang:
> *"Bagaimana kita membuktikan secara statistik bahwa sinyal neutrino yang terdeteksi oleh IceCube benar-benar berakar dari proses astrofisika di blazar TXS 0506+056 dan bukan fluktuasi acak latar belakang atmosfer?"*
- **Pada D1:** Apakah alert IceCube berkorelasi spasial lebih sering dengan blazar Fermi-LAT daripada kebetulan acak?
- **Pada D2:** Apakah event neutrino di sekitar TXS 0506+056 menunjukkan pengelompokan temporal (flare) yang signifikan melebihi fluktuasi latar belakang mantap?

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Fondasi Infrastruktur & Pra-Registrasi (Gerbang G0 & G1)
- [x] Menginisialisasi repositori Git dan memastikan remote SSH `git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git` terhubung aktif.
- [x] Mengesahkan dan membekukan dokumen pra-registrasi [`logs/rencana_analisis.md`](../../logs/rencana_analisis.md) sebelum tim menyentuh data teramati (*unblinding*).
- [ ] Menyelenggarakan rapat tim mingguan dan memverifikasi presensi serta catatan tugas di [`logs/log_kerja.md`](../../logs/log_kerja.md).
- [ ] Mempersiapkan kerangka naskah laporan tunggal [`doc/report/laporan.tex`](../report/laporan.tex) (A4, Times New Roman 12, spasi 1.5).

### 📅 MINGGU 2: Integrasi Pipeline End-to-End & Uji Null Test (Gerbang G2)
- [ ] Mengawal integrasi antara luaran data bersih D1 (`icecat_clean.parquet`) dan D2 (`events_clean.parquet`).
- [ ] Mengawasi pelaksanaan *Null Test* sintetik pada Notebook 04 untuk memastikan algoritma bebas dari bias deteksi palsu.
- [ ] Mulai menulis draf **Bab 1 (Pendahuluan)** dan **Bab 2 (Data)** pada `laporan.tex`.

### 📅 MINGGU 3: Analisis Penuh, Validasi, & Pembekuan Kode (Gerbang G3)
- [ ] Memastikan eksekusi simulasi Monte Carlo scrambling ($M \ge 1.000$) pada D1 dan D2 selesai tepat waktu.
- [ ] Mengawal audit ketertelusuran angka (*traceability audit*): setiap angka di naskah laporan harus cocok persis dengan file JSON di `results/tables/`.
- [ ] Menegakkan **Code Freeze (v1.0)**: menguji bahwa seluruh sel dari 11 notebook dapat dijalankan via *Restart & Run All* tanpa intervensi manual.
- [ ] Mengintegrasikan draf **Bab 3 (Metode)** dan **Bab 4 (Hasil)** ke dalam laporan.

### 📅 MINGGU 4: Replikasi Silang, Finalisasi Laporan, & Mini-Simposium (Gerbang G4)
- [ ] Menghubungi koordinator kelompok mitra untuk pertukaran repositori pada uji replikasi silang independen.
- [ ] Mengisi Formulir Laporan Replikasi resmi (Lampiran E Panduan).
- [ ] Melakukan kompilasi akhir `laporan.tex` menjadi `laporan.pdf` (target ketat: 6–8 halaman isi).
- [ ] Mengoordinasikan pembuatan Poster Ilmiah ukuran A1 potret untuk mini-simposium kelas.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

Sebagai koordinator, Anda wajib menguasai gambaran besar (*big picture*) dari seluruh instrumen proyek:

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Pemahaman Integrasi D1 + D2"]:::main --> B["Konsep Alert Real-Time (D1)\n- Sistem GCN IceCube\n- Arti sejati Signalness"]:::sub
    A --> C["Konsep Domain Waktu (D2)\n- Normalisasi Livetime Musim\n- S/B Ratio pada Flare"]:::sub
    
    B --> D["Metodologi Inferensi Statistik\n- Randomisasi Spasial RA (D1)\n- In-Season Time Scrambling (D2)\n- Koreksi Trial Factor"]:::main
    C --> D

    D --> E["Integritas & Reproduksibilitas\n- Pra-registrasi sebelum Unblinding\n- Audit Angka di Laporan (LaTeX)\n- Replikasi Silang Antar-Kelompok"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Mengapa pra-registrasi radius dan katalog sumber wajib dilakukan sebelum melihat data?**
   * *Jawaban:* Untuk mencegah *look-elsewhere effect* dan *p-hacking*. Jika kita memilih parameter setelah melihat penumpukan data (*a posteriori*), signifikansi statistik yang diperoleh akan terbiaskan menjadi terlalu optimis semu akibat pengujian hipotesis ganda tanpa koreksi *trial factor*.
2. **Apa perbedaan antara analisis time-integrated dan time-dependent pada sumber yang berkilat?**
   * *Jawaban:* Analisis *time-integrated* mengumpulkan seluruh event selama 10 tahun, sehingga letupan sinyal pendek (~150 hari) akan tenggelam dalam akumulasi latar belakang atmosferik 10 tahun. Analisis *time-dependent* membatasi jendela waktu di sekitar flare, memaksimalkan rasio sinyal terhadap latar ($S/B$).
3. **Mengapa kelompok memilih format laporan LaTeX tunggal?**
   * *Jawaban:* Untuk memastikan kepatuhan 100% pada format resmi UNAIR, manajemen sitasi otomatis, tata letak tabel/gambar yang presisi, serta penjaminan batas panjang artikel 6–8 halaman isi sesuai ketentuan Bab 10 Panduan Resmi.
