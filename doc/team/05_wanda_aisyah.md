# 🛡️ Panduan Spesialisasi & Rencana Kerja: Wanda Aisyah
### Penjamin Mutu (Quality Assurance / QA) & Validasi Replikasi
**NIM:** 182231021 | **Peran Resmi:** Penjamin Mutu Kelompok D3  
**Fokus Spesialisasi:** Audit Ketertelusuran Angka (*Traceability Audit*), Validasi Kuantitatif vs Literatur Resmi (*Science 2018* & *ApJS 2023*), Verifikasi Keterulangan Eksekusi (*Cross-Machine Testing*), dan Penyiapan Paket Replikasi Independen (Gerbang G3 & G4).

---

## 🎯 1. Gambaran Umum Peran & Tanggung Jawab Kunci
Sebagai Penjamin Mutu (QA), Anda adalah "auditor internal" independen tim. Tanggung jawab utama Anda adalah memastikan bahwa:
1. Setiap angka, tabel, dan grafik yang tertulis di naskah laporan ([`doc/report/laporan.pdf`](../report/laporan.pdf)) memiliki **ketertelusuran 100% (*traceability*)** ke sel kode *notebook* dan berkas data di `results/tables/`.
2. Seluruh *notebook* (dari `00` sampai `07`) dapat dieksekusi secara mulus dari sel pertama sampai terakhir tanpa galat (*zero intervention*) di lingkungan/laptop mana pun.
3. Seluruh kepatuhan terhadap Panduan Proyek (Bab 10, Bab 11, Lampiran G) terpenuhi sebelum laporan dikumpulkan.

---

## 🛠️ 2. Masterplan Operasional per Minggu (Timeline & Deliverables)

### 📅 MINGGU 1: Audit Lingkungan Komputasi & Pemeriksaan Checksum (Gerbang G0 & G1)
- [x] Memastikan keseragaman pustaka Python (`numpy 2.5.4`, `scipy 1.18.1`, `pandas 3.1.1`, `astropy 8.0.2`, `matplotlib 3.11.2`, `pyarrow 26.0.1`) di seluruh laptop anggota.
- [x] Memeriksa kecocokan hash SHA-256 data mentah pada [`logs/checksum_data_mentah.txt`](../../logs/checksum_data_mentah.txt).
- [x] Memeriksa pengisian evaluasi Gerbang G0 dan G1 di [`logs/data_quality_log.md`](../../logs/data_quality_log.md).

### 📅 MINGGU 2: Pengujian Cross-Machine & Verifikasi Null Test (Gerbang G2)
- [ ] Menjalankan *notebook* hasil kerja Azzam (`01` dan `02`) serta Adrian (`04`) secara mandiri di laptop anggota lain dari awal sampai akhir (*Restart & Run All*) — *belum dilakukan lintas mesin*.
- [x] Memastikan *seed* acak generator (`SEED = 42`) tercatat dan menghasilkan keluaran yang identik.
- [x] Memverifikasi bahwa uji *Null Test* pada data acak tanpa sinyal menghasilkan luaran yang stabil ($\mu = 170{,}31 \pm 7{,}10$ vs Poisson $174{,}78$).

### 📅 MINGGU 3: Audit Ketertelusuran Laporan & Pembekuan Kode (Gerbang G3)
- [x] Melakukan **Traceability Audit**: memverifikasi bahwa seluruh angka di naskah laporan (`doc/report/sections/`) cocok persis dengan file JSON di `results/tables/`.
- [x] Menyusun tabel validasi kuantitatif format LaTeX (`results/tables/tabel_validasi.tex`) membandingkan hasil tim dengan rilis resmi ICECAT-1 (Abbasi et al., ApJS 2023).
- [x] Menegakkan **Code Freeze (v1.0)**: mengunci seluruh *notebook* (`00`–`07`) dan menyiapkan berkas paket replikasi di `doc/PAKET_REPLIKASI_D1.md`.

### 📅 MINGGU 4: Audit Replikasi Silang dengan Kelompok D1 (Gerbang G4)
- [ ] Menerima dan menguji repositori milik **Kelompok D1**: memeriksa apakah kode kelompok mitra dapat direproduksi di laptop kita dan apakah hasilnya kompatibel.
- [ ] Membantu koordinator mengisi lembar evaluasi resmi Formulir Laporan Replikasi (Lampiran E Panduan).
- [ ] Memeriksa seluruh daftar periksa kepatuhan Lampiran G sebelum laporan akhir dikumpulkan.

---

## 📘 3. Roadmap Penguasaan Konsep & Simulasi Ujian

```mermaid
flowchart TD
    classDef main fill:#1a237e,stroke:#3f51b5,stroke-width:2px,color:#ffffff;
    classDef sub fill:#0d47a1,stroke:#42a5f5,stroke-width:1.5px,color:#ffffff;
    classDef out fill:#004d40,stroke:#26a69a,stroke-width:2px,color:#ffffff;

    A["Penjaminan Mutu & Reproduksibilitas Ilmiah"]:::main --> B["Integritas Data & Audit Lingkungan\n- Verifikasi SHA-256 Checksum\n- Audit Data-Quality Log (G0/G1)\n- Standardisasi Environment Python"]:::sub
    A --> C["Traceability & Validasi Kuantitatif\n- Pencocokan Angka Laporan vs JSON\n- Benchmark vs IceCube ApJS 2023\n- Tabel Validasi 6 Kolom"]:::sub
    
    B --> D["Pengujian Keterulangan Eksekusi\n- Cross-Machine Testing\n- Ketiadaan Intervensi Manual\n- Verifikasi Random Seed (G2)"]:::main
    C --> D

    D --> E["Protokol Replikasi Eksternal\n- Code Freeze v1.0 (G3)\n- Replikasi Silang Kelompok D1\n- Kepatuhan Lampiran G & E (G4)"]:::out
```

### 🎯 Pertanyaan Ujian Wajib yang Harus Anda Kuasai:
1. **Bagaimana Anda menjamin bahwa tidak ada angka di laporan yang dikarang atau mengalami salah ketik (*traceability audit*)?**
   * *Jawaban:* Setiap angka numerik, tabel, dan grafik di naskah laporan LaTeX di-generate secara otomatis melalui *pipeline* kode dan diekspor ke format JSON (`results/tables/hasil_d1_crossmatch.json`) atau tabel TeX. Saya melakukan pencocokan silang antara nilai di naskah laporan dengan sel kode *notebook* sumbernya, sehingga seluruh klaim kuantitatif dapat ditelusuri ke kode asal.
2. **Apa yang Anda periksa saat melakukan pengujian replikasi terhadap kode kelompok mitra (Kelompok D1)?**
   * *Jawaban:* Saya memeriksa apakah repositori kelompok mitra memiliki instruksi dependensi yang jelas (`requirements.txt`), apakah *notebook* mereka dapat dijalankan dari awal (*Restart & Run All*) tanpa galat, apakah penanganan *seed* acak konsisten, dan apakah nilai $N_{\text{cocok}}$ serta $p$-value empiris yang mereka hasilkan konsisten dengan hasil kelompok kami dalam batas ketidakpastian statistik.
3. **Mengapa *Code Freeze* wajib dilakukan sebelum draf laporan diserahkan ke kelompok replikator?**
   * *Jawaban:* Untuk memastikan bahwa naskah laporan yang dibaca oleh kelompok replikator merujuk persis pada versi kode yang sama (v1.0). Jika kode terus diubah saat proses replikasi sedang berlangsung, angka-angka hasil analisis akan bergeser sehingga memicu kebingungan dan kegagalan replikasi independen.
