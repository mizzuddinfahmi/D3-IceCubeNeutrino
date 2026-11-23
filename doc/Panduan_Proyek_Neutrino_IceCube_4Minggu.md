# Panduan Proyek Kelompok: Analisis Data Neutrino IceCube
**Mata Kuliah:** Fisika Partikel  
**Tema:** Nobel Fisika 2026 (Francis Halzen — IceCube Neutrino Observatory)  
**Rancangan:** 4 Minggu (8 pertemuan, asumsi 2 pertemuan per minggu)  
**Peserta:** 55 mahasiswa, 11 kelompok beranggotakan 5 orang  
**Bentuk Tugas:** Proyek kelompok berbasis data nyata  

---

```mermaid
graph TD
    classDef main fill:#e3f2fd,stroke:#1565c0,stroke-width:2px;
    classDef stage fill:#f1f8e9,stroke:#558b2f,stroke-width:1.5px;
    classDef gate fill:#fff8e1,stroke:#f57f17,stroke-width:1.5px;

    Start["Kick-off: Pembagian Jalur & Setup (Pertemuan 1-2)"]:::main --> W1["Minggu 1: Fondasi Data & Audit"]:::stage
    W1 --> G0_G1["Gerbang G0 (Data Cukup) & G1 (Audit & Plot Selesai)"]:::gate
    G0_G1 --> W2["Minggu 2: Model & Pipeline End-to-End"]:::stage
    W2 --> G2["Gerbang G2 (Model Valid & Null Test Lulus)"]:::gate
    G2 --> W3["Minggu 3: Analisis Penuh, Ketidakpastian & Validasi"]:::stage
    W3 --> G3["Gerbang G3: Code Freeze v1.0 & Siap Replikasi"]:::gate
    G3 --> W4["Minggu 4: Replikasi Silang, Laporan Akhir & Simposium"]:::stage
    W4 --> G4["Gerbang G4: Pengumpulan Akhir (H+1 Simposium)"]:::gate
```

---

## Daftar Isi
- [1. Pendahuluan](#1-pendahuluan)
  - [1.1 Mengapa neutrino, dan mengapa sekarang](#11-mengapa-neutrino-dan-mengapa-sekarang)
  - [1.2 Apa yang berbeda dari tugas biasa](#12-apa-yang-berbeda-dari-tugas-biasa)
  - [1.3 Cara memakai panduan ini](#13-cara-memakai-panduan-ini)
- [2. Ringkasan Proyek](#2-ringkasan-proyek)
  - [2.1 Capaian pembelajaran](#21-capaian-pembelajaran)
  - [2.2 Luaran dan tenggat](#22-luaran-dan-tenggat)
  - [2.3 Dua tingkat target](#23-dua-tingkat-target)
  - [2.4 Perkiraan beban kerja](#24-perkiraan-beban-kerja)
- [3. Organisasi Kelompok dan Integritas Akademik](#3-organisasi-kelompok-dan-integritas-akademik)
  - [3.1 Peran dalam kelompok](#31-peran-dalam-kelompok)
  - [3.2 Aturan kerja](#32-aturan-kerja)
  - [3.3 Integritas akademik](#33-integritas-akademik)
- [4. Rancangan 4 Minggu](#4-rancangan-4-minggu)
  - [4.1 Gambaran umum](#41-gambaran-umum)
  - [4.2 Minggu 1: Fondasi data](#42-minggu-1-fondasi-data)
  - [4.3 Minggu 2: Model dan pipeline end-to-end](#43-minggu-2-model-dan-pipeline-end-to-end)
  - [4.4 Minggu 3: Analisis penuh, ketidakpastian, validasi](#44-minggu-3-analisis-penuh-ketidakpastian-validasi)
  - [4.5 Minggu 4: Replikasi, penulisan akhir, simposium](#45-minggu-4-replikasi-penulisan-akhir-simposium)
- [5. Primer Fisika](#5-primer-fisika)
  - [5.1 Neutrino dalam Model Standar](#51-neutrino-dalam-model-standar)
  - [5.2 Cahaya Cherenkov dan deteksi](#52-cahaya-cherenkov-dan-deteksi)
  - [5.3 Fluks latar dan fluks astrofisika](#53-fluks-latar-dan-fluks-astrofisika)
  - [5.4 Dari mana neutrino astrofisika berasal](#54-dari-mana-neutrino-astrofisika-berasal)
  - [5.5 Osilasi neutrino](#55-osilasi-neutrino)
  - [5.6 Resonansi Glashow](#56-resonansi-glashow)
- [6. Primer Statistik](#6-primer-statistik)
  - [6.1 Data event sebagai proses Poisson](#61-data-event-sebagai-proses-poisson)
  - [6.2 Estimasi latar dengan scrambling](#62-estimasi-latar-dengan-scrambling)
  - [6.3 Likelihood pencarian sumber titik](#63-likelihood-pencarian-sumber-titik)
  - [6.4 Distribusi TS, p-value, dan sigma](#64-distribusi-ts-p-value-dan-sigma)
  - [6.5 Trial factor](#65-trial-factor)
  - [6.6 Ketidakpastian](#66-ketidakpastian)
  - [6.7 Sensitivitas dan discovery potential](#67-sensitivitas-dan-discovery-potential)
  - [6.8 Kesalahan statistik yang sering terjadi](#68-kesalahan-statistik-yang-sering-terjadi)
- [7. Data dan Lingkungan Komputasi](#7-data-dan-lingkungan-komputasi)
  - [7.1 Dataset yang tersedia](#71-dataset-yang-tersedia)
  - [7.2 Batasan penggunaan yang harus dipahami](#72-batasan-penggunaan-yang-harus-dipahami)
  - [7.3 Mengelola data](#73-mengelola-data)
  - [7.4 Lingkungan Python](#74-lingkungan-python)
  - [7.5 Membaca README dengan benar (Gerbang 0)](#75-membaca-readme-dengan-benar-gerbang-0)
- [8. Pipeline Inti Langkah demi Langkah](#8-pipeline-inti-langkah-demi-langkah)
  - [8.1 Langkah 1: Akuisisi dan audit data](#81-langkah-1-akuisisi-dan-audit-data)
  - [8.2 Langkah 2: Transformasi dan visualisasi](#82-langkah-2-transformasi-dan-visualisasi)
  - [8.3 Langkah 3: Estimasi latar](#83-langkah-3-estimasi-latar)
  - [8.4 Langkah 4: Inferensi statistik](#84-langkah-4-inferensi-statistik)
  - [8.5 Langkah 5: Ketidakpastian](#85-langkah-5-ketidakpastian)
  - [8.6 Langkah 6: Validasi](#86-langkah-6-validasi)
  - [8.7 Langkah 7: Interpretasi fisika](#87-langkah-7-interpretasi-fisika)
  - [8.8 Pola notebook dan penyimpanan hasil](#88-pola-notebook-dan-penyimpanan-hasil)
- [9. Panduan Jalur Analisis](#9-panduan-jalur-analisis)
  - [9.1 Pertanyaan wajib untuk semua kelompok](#91-pertanyaan-wajib-untuk-semua-kelompok)
  - [9.2 Jalur A: Pencarian Sumber Titik (A1, A2, A3)](#92-jalur-a-pencarian-sumber-titik)
  - [9.3 Jalur B: Respons Detektor dan Fluks (B1, B2)](#93-jalur-b-respons-detektor-dan-fluks)
  - [9.4 Jalur C: Fluks Neutrino Difus (HESE) (C1, C2)](#94-jalur-c-fluks-neutrino-difus-hese)
  - [9.5 Jalur D: Alert dan Domain Waktu (D1, D2)](#95-jalur-d-alert-dan-domain-waktu)
  - [9.6 Jalur E: Fisika Partikel Inti (E1, E2)](#96-jalur-e-fisika-partikel-inti)
- [10. Panduan Penulisan Laporan](#10-panduan-penulisan-laporan)
  - [10.1 Struktur dan anggaran halaman](#101-struktur-dan-anggaran-halaman)
  - [10.2 Aturan angka, gambar, dan tabel](#102-aturan-angka-gambar-dan-tabel)
  - [10.3 Hierarki klaim](#103-hierarki-klaim)
  - [10.4 Sitasi](#104-sitasi)
  - [10.5 Keterbatasan dan deklarasi alat bantu](#105-keterbatasan-dan-deklarasi-alat-bantu)
  - [10.6 Kesalahan penulisan yang sering terjadi](#106-kesalahan-penulisan-yang-sering-terjadi)
- [11. Poster dan Mini-simposium](#11-poster-dan-mini-simposium)
- [12. Replikasi antar Kelompok](#12-replikasi-antar-kelompok)
- [13. Penilaian](#13-penilaian)
- [14. Pertanyaan yang Sering Muncul dan Pemecahan Masalah](#14-pertanyaan-yang-sering-muncul-dan-pemecahan-masalah)
- [Lampiran A: Lembar Rumus](#lampiran-a-lembar-rumus)
- [Lampiran B: Glosarium](#lampiran-b-glosarium)
- [Lampiran C: Templat Log Kerja dan Penilaian Sejawat](#lampiran-c-templat-log-kerja-dan-penilaian-sejawat)
- [Lampiran D: Templat Data-quality Log](#lampiran-d-templat-data-quality-log)
- [Lampiran E: Formulir Laporan Replikasi](#lampiran-e-formulir-laporan-replikasi)
- [Lampiran F: Kerangka Laporan dalam LaTeX](#lampiran-f-kerangka-laporan-dalam-latex)
- [Lampiran G: Daftar Periksa](#lampiran-g-daftar-periksa)
- [Lampiran H: Referensi](#lampiran-h-referensi)

---
Pendahuluan


## 1.1 Mengapa neutrino, dan mengapa sekarang

Pada 6 Oktober 2026, Akademi Ilmu Pengetahuan Kerajaan Swedia mengumumkan bahwa Hadiah Nobel Fisika 2026 diberikan kepada Francis Halzen (University of Wisconsin-Madison) atas
kontribusi menentukan pada IceCube Neutrino Observatory dan penemuan neutrino berenergi
tinggi dari asal astrofisika. Halzen adalah satu-satunya penerima hadiah tahun ini.
IceCube adalah detektor neutrino seukuran kilometer kubik yang dibangun di dalam es Kutub
Selatan. Neutrino hampir tidak berinteraksi dengan materi, tetapi sesekali sebuah neutrino
bertumbukan dengan inti atom di es. Partikel bermuatan yang terbentuk bergerak lebih cepat
daripada cahaya di dalam es dan memancarkan cahaya Cherenkov biru. Ribuan sensor optik
merekam cahaya itu, dan dari polanya arah serta energi neutrino direkonstruksi. Neutrino tidak
dibelokkan medan magnet dan hampir tidak diserap, sehingga ia dapat dipakai sebagai pembawa
informasi langsung dari sumber kosmik yang jauh. Inilah dasar astronomi neutrino.


## 1.2 Apa yang berbeda dari tugas biasa

Anda tidak diminta merangkum paper pemenang Nobel. Anda akan menganalisis data nyata
yang dirilis kolaborasi IceCube kepada publik, mulai dari berkas mentah sampai kesimpulan
statistik, lalu membandingkan hasil Anda dengan hasil yang dipublikasikan. Beberapa konsekuensinya perlu dipahami sejak awal.
 Data nyata tidak rapi. Anda harus memeriksa satuan, definisi kolom, dan batas penggunaan data sebelum menghitung apa pun.
 Hasil Anda boleh lebih lemah daripada hasil publikasi, dan hal itu justru bagian dari
pelajaran. Rilis publik memuat informasi yang lebih sederhana daripada analisis internal
kolaborasi. Menjelaskan mengapa hasil berbeda adalah kemampuan ilmiah yang dinilai.
 Setiap angka di laporan harus berasal dari kode yang dapat dijalankan ulang oleh orang
lain. Angka yang tidak dapat ditelusuri ke kode dianggap tidak ada.
 Kelompok lain akan mencoba mereplikasi analisis Anda. Tulislah dengan asumsi bahwa
orang lain harus bisa mengulanginya.


## 1.3 Cara memakai panduan ini

Panduan ini dirancang untuk dibaca berurutan pada minggu pertama, lalu dipakai sebagai
rujukan sepanjang proyek.

Bab

Isi

2
3
4

Ringkasan proyek: tujuan, luaran, dua tingkat target, beban kerja
Organisasi kelompok, peran, dan integritas akademik
Rancangan 4 minggu: jadwal, tugas tiap peran, tonggak dan gerbang mutu
Primer fisika: neutrino, deteksi, fluks, osilasi, resonansi Glashow
Primer statistik: likelihood, test statistic, pseudo-experiment, trial
factor
Data dan lingkungan komputasi
Pipeline inti langkah demi langkah, dengan kerangka kode
Panduan 11 jalur analisis (A1 sampai E2)
Panduan penulisan laporan
Poster dan mini-simposium
Replikasi antar kelompok
Penilaian
Pertanyaan yang sering muncul dan pemecahan masalah
Lembar rumus, glosarium, templat, daftar periksa, referensi

5
6
7
8
9
10
11
12
13
14
Lampiran


# 2 Ringkasan Proyek


## 2.1 Capaian pembelajaran

Setelah menyelesaikan proyek ini, Anda mampu:
1. memuat, membersihkan, dan mengaudit dataset fisika partikel atau astropartikel nyata;
2. mentransformasi koordinat (ekuatorial ke galaktik), membuat histogram dan peta langit;
3. mengestimasi latar belakang langsung dari data (scrambling right ascension) dan dengan
pseudo-experiment Monte Carlo;
4. menerapkan inferensi statistik: likelihood Poisson, test statistic, p-value, konversi ke signifikansi (sigma), dan koreksi trial factor;
5. mengkuantifikasi ketidakpastian dan menguji kepekaan hasil terhadap pilihan analisis;
6. memvalidasi hasil sendiri terhadap angka publikasi dan menjelaskan selisihnya;
7. menafsirkan hasil secara fisis: asal-usul neutrino kosmik, interaksi lemah, osilasi, resonansi
Glashow;
8. menghasilkan analisis yang reproducible dan dapat direplikasi kelompok lain.


## 2.2 Luaran dan tenggat

No

Luaran

Format

Tenggat

1

Hasil
Gerbang
0
(data
memenuhi kebutuhan jalur)
Rencana analisis
Data-quality log versi 1

Catatan 1 halaman

Pertemuan 2

PDF 1 halaman
Templat Lampiran
D
PDF 2 halaman
Notebook
dan
PDF
Templat Lampiran
E
PDF, A1 potret
PDF, 6 sampai 8
halaman
Berkas notebook,
Lampiran C
PDF 1 halaman

Akhir Minggu 1
Akhir Minggu 1

2
3
4
5

7
8

Draf bagian Data dan Metode
Notebook beku (v1), draf laporan, draf poster
Laporan replikasi untuk kelompok lain
Poster untuk simposium
Laporan akhir

9

Notebook akhir dan log kerja

10

Refleksi individu

6


## 2.3 Akhir Minggu 2

Akhir Minggu 3
Pertemuan 7
Pertemuan 8
H+1 setelah simposium
H+1 setelah simposium
H+1 setelah simposium

Dua tingkat target

Karena waktunya hanya empat minggu, setiap jalur memiliki dua tingkat target.
Tingkat minimum (wajib). Versi analisis yang disederhanakan tetapi benar secara statistik. Semua kelompok harus mencapainya. Tingkat ini cukup untuk nilai yang baik jika
dikerjakan dengan teliti, divalidasi, dan dijelaskan dengan jujur.
Tingkat lanjut (untuk nilai tertinggi). Penambahan model yang lebih realistis, misalnya
suku energi pada likelihood, atau penggunaan matriks respons detektor. Tingkat lanjut
hanya bernilai jika tingkat minimum sudah kokoh.
Satu analisis minimum yang teruji lebih berharga daripada analisis lanjut yang tidak bisa dijalankan ulang.


## 2.4 Perkiraan beban kerja

Rancangan ini mengasumsikan sekitar 8 sampai 10 jam kerja per orang per minggu di luar jam
tatap muka. Jika beban Anda berbeda, bicarakan dengan dosen pada Minggu 1, bukan pada
Minggu 3.

Organisasi Kelompok dan Integritas Akademik


## 3.1 Peran dalam kelompok

Setiap kelompok terdiri dari lima orang. Setiap orang memegang satu peran utama, tetapi semua
anggota harus memahami seluruh pipeline dan mampu menjelaskannya saat tanya jawab. Peran
dianjurkan dirotasi pada Minggu 3.
Peran

Tanggung jawab

Koordinator

Jadwal, pembagian tugas, integrasi hasil, komunikasi dengan dosen,
memastikan tenggat terpenuhi
Akuisisi, pemeriksaan integritas berkas, pembersihan, audit, transformasi data, data-quality log
Likelihood, test statistic, pseudo-experiment, ketidakpastian, trial
factor
Interpretasi fisis, perhitungan manual pendukung, hubungan dengan
literatur dan hasil Nobel
Memeriksa setiap angka di laporan terhadap keluaran kode, versi
data, sitasi, dan kemampuan notebook dijalankan dari awal

Analis data
Analis statistik
Analis fisika
Penjamin mutu


## 3.2 Aturan kerja

 Kelompok bertemu minimal dua kali per minggu di luar jam kuliah, masing-masing minimal 60 menit. Catat hasilnya di log kerja (Lampiran C).
 Gunakan satu repositori bersama. Disarankan Git. Bila tidak, gunakan folder bersama
dengan aturan penamaan versi yang konsisten.
 Data mentah tidak boleh diubah. Semua pengolahan menghasilkan berkas baru di folder
terpisah.
 Setiap keputusan analisis (misalnya radius pencarian, jumlah bin, seleksi event) dicatat beserta alasannya. Keputusan yang diambil setelah melihat hasil harus diberi tanda khusus.
 Masalah teknis yang macet lebih dari dua hari harus dibawa ke klinik analisis atau ke
dosen. Jangan menunggu sampai Minggu 3.


## 3.3 Integritas akademik

1. Semua angka, tabel, dan gambar berasal dari kode yang Anda jalankan sendiri. Tidak ada
angka yang diperkirakan, dikarang, atau disalin dari paper tanpa label sumber.
2. Setiap angka dari publikasi dikutip dengan sumbernya dan dibedakan jelas dari hasil Anda.
3. Data dan perangkat lunak pihak lain disitasi sesuai format sitasi yang tertera pada halaman
rilisnya.
4. Diskusi antar kelompok diperbolehkan pada tingkat gagasan. Menyalin kode atau teks
kelompok lain tidak diperbolehkan. Kerja sama formal antar kelompok hanya terjadi
pada sesi replikasi (Bab 12).

5. Jika dosen mengizinkan penggunaan alat bantu, termasuk asisten AI, deklarasikan penggunaannya di laporan (alat apa, untuk apa). Anda tetap bertanggung jawab penuh atas
kebenaran setiap angka dan setiap klaim. Hasil yang tidak dapat Anda jelaskan dan
jalankan ulang tidak dapat diterima.


# 4 Rancangan 4 Minggu


## 4.1 Gambaran umum

Rancangan berikut mengasumsikan dua pertemuan per minggu. Sesuaikan dengan jadwal kuliah
yang sebenarnya.
Minggu
1
2

3
4

Fokus

Tonggak (milestone)

Gerbang

Fondasi: akuisisi, audit,
transformasi data
Model: latar belakang,
likelihood, pipeline endto-end tingkat minimum
Analisis penuh, ketidakpastian, validasi
Replikasi, penulisan akhir,
simposium

M1: rencana analisis, data-quality log
v1, tiga gambar awal, hasil Gerbang 0
M2: pipeline berjalan dan menghasilkan angka pertama, draf bagian
Data dan Metode
M3: notebook beku v1, draf laporan
lengkap, draf poster
M4: laporan replikasi, poster, laporan
akhir, notebook akhir, refleksi

G0, G1
G2

G3
G4

Gerbang mutu (G0 sampai G4) adalah titik pemeriksaan sederhana yang harus Anda lolos
sebelum melangkah ke tahap berikutnya. Isinya dijelaskan pada tiap minggu di bawah.


## 4.2 Minggu 1: Fondasi data

Tujuan. Pada akhir minggu, data jalur Anda sudah dimuat, diaudit, dan divisualisasikan, dan
kelompok sudah memiliki rencana analisis yang realistis.
Pertemuan 1 (kick-off ).
 Paparan dosen: Nobel Fisika 2026, IceCube, dan gambaran proyek.
 Undian jalur, pembentukan kelompok, pembagian peran.
 Pemasangan lingkungan Python (Bab 7) dan tur dataset.
 Pembacaan README dataset jalur Anda (Gerbang 0).

Pertemuan 2 (klinik data).
 Lokakarya pemuatan, audit, dan transformasi data (Bab 8, Langkah 1 dan 2).
 Setiap kelompok menyerahkan hasil Gerbang 0 dan menunjukkan histogram pertama.

Tugas mandiri menurut peran.

Peran

Tugas Minggu 1

Koordinator

Menyusun rencana analisis 1 halaman (pertanyaan, data, metode,
risiko, pembagian tugas); memastikan repositori dan struktur folder
berdiri
Mengunduh data, memeriksa checksum, memuat semua berkas,
menulis data-quality log v1
Mempelajari Bab 6; menguji fungsi TS pada data tiruan (Bab 8,
Langkah 4)
Membaca primer Bab 5 dan README; menyiapkan perhitungan
manual awal yang relevan dengan jalur
Memastikan lingkungan Python seragam di semua anggota;
memeriksa definisi kolom dan satuan terhadap README

Analis data
Analis statistik
Analis fisika
Penjamin mutu

Tonggak M1 (akhir Minggu 1).
1. Rencana analisis 1 halaman.
2. Data-quality log versi 1.
3. Tiga gambar awal: histogram energi (log), distribusi deklinasi atau variabel utama jalur,
dan peta langit event (atau grafik utama jalur).
4. Catatan Gerbang 0.
Gerbang G0 (data cukup untuk jalur). Jawab ya atau tidak untuk tiap pertanyaan, dan
bawa ke dosen jika ada yang tidak:
- [ ] Apakah berkas data jalur kami dapat dibuka dan dibaca?
- [ ] Apakah semua variabel yang dibutuhkan jalur (posisi, energi, galat sudut, waktu, atau
yang setara) tersedia?
- [ ] Apakah README mendefinisikan satuan dan arti tiap kolom, dan sudah kami baca seluruhnya?
- [ ] Apakah ada batasan penggunaan data yang memengaruhi rencana kami?
- [ ] Bila data kurang, apakah kami sudah punya rencana cadangan yang disetujui dosen?
Gerbang G1 (siap masuk ke model).
- [ ] Data-quality log v1 sudah mencatat jumlah baris, rentang nilai, nilai hilang, duplikat.
- [ ] Tiga gambar awal tampak masuk akal secara fisis (misalnya tidak ada deklinasi di luar
[−90◦ , 90◦ ]).
- [ ] Rencana analisis menyebut tingkat minimum dengan jelas.


## 4.3 Minggu 2: Model dan pipeline end-to-end

Tujuan. Pada akhir minggu, versi tingkat minimum dari analisis jalur Anda sudah berjalan
dari data mentah sampai angka akhir, walaupun belum dipoles.
Pertemuan 3 (lokakarya statistik).

 Demonstrasi dosen pada data tiruan: likelihood Poisson, test statistic, scrambling RA,
pseudo-experiment, konversi p-value ke sigma.
 Latihan singkat: setiap kelompok menjalankan TS pada data tiruan dan memeriksa bahwa
distribusinya masuk akal.

Pertemuan 4 (check-in per kelompok, 10 menit).
 Kelompok menunjukkan pipeline berjalan end-to-end.
 Dosen memeriksa asumsi dan memberi arahan untuk tingkat lanjut.

Tugas mandiri menurut peran.
Peran

Tugas Minggu 2

Koordinator

Mengintegrasikan kode menjadi satu notebook yang berjalan berurutan; menjaga rencana tetap realistis
Membangun fungsi pemuatan dan transformasi final; menyiapkan
data untuk estimasi latar
Menerapkan likelihood, TS, scrambling RA, dan pseudo-experiment
pada data jalur
Menulis draf bagian Data dan Metode; menyiapkan perhitungan
manual yang akan dibandingkan dengan keluaran kode
Menjalankan notebook dari awal pada mesin lain; mencatat semua
versi paket dan seed acak

Analis data
Analis statistik
Analis fisika
Penjamin mutu

Tonggak M2 (akhir Minggu 2).
1. Pipeline tingkat minimum berjalan dan menghasilkan angka pertama (TS, jumlah sinyal
terbaik, parameter fit, atau besaran jalur Anda).
2. Draf bagian Data dan Metode, 2 halaman.
Gerbang G2 (model dapat dipercaya).
- [ ] Pada data yang sudah diacak (tanpa sinyal), TS atau statistik utama kami bersifat seperti
yang diharapkan (bukan selalu besar, bukan selalu nol).
- [ ] Notebook dapat dijalankan dari sel pertama sampai terakhir tanpa intervensi manual.
- [ ] Seed acak dan versi data tercatat.
- [ ] Satu angka kunci sudah dihitung dengan dua cara (kode dan hitung manual), dan hasilnya
cocok.


## 4.4 Minggu 3: Analisis penuh, ketidakpastian, validasi

Tujuan. Menyelesaikan analisis, menghitung ketidakpastian, dan memvalidasi terhadap benchmark. Pada akhir minggu, notebook dibekukan (code freeze).
Pertemuan 5 (klinik analisis).

 Kelompok membawa satu masalah teknis atau statistik terbuka untuk dibahas.
 Pembahasan interpretasi: apa yang boleh dan tidak boleh disimpulkan dari angka Anda.

Pertemuan 6 (konsolidasi dan pembekuan).
 Pemeriksaan bersama daftar periksa pembekuan (Lampiran G).
 Kelompok menyerahkan notebook v1 beku dan draf laporan kepada kelompok replikator.

Tugas mandiri menurut peran.
Peran

Tugas Minggu 3

Koordinator

Mengatur penggabungan draf laporan; memastikan setiap bagian laporan punya penanggung jawab
Analisis kepekaan terhadap pilihan seleksi dan binning; memperbarui
data-quality log
Ketidakpastian (profil likelihood atau bootstrap), trial factor, tingkat
lanjut bila memungkinkan
Validasi terhadap benchmark publikasi; menulis Diskusi dan Keterbatasan; menjawab pertanyaan wajib jalur
Memeriksa setiap angka di draf laporan terhadap keluaran notebook;
menyiapkan paket replikasi

Analis data
Analis statistik
Analis fisika
Penjamin mutu

Tonggak M3 (akhir Minggu 3).
1. Notebook v1 beku dengan label versi.
2. Draf laporan lengkap (semua bagian).
3. Draf poster.
4. Paket replikasi diserahkan kepada kelompok replikator: notebook, instruksi lingkungan,
daftar angka kunci, dan lokasi data.
Gerbang G3 (siap direplikasi).
- [ ] Notebook berjalan dari awal sampai akhir di mesin yang bukan milik penulisnya.
- [ ] Setiap angka di draf laporan dapat ditelusuri ke satu sel notebook.
- [ ] Validasi terhadap benchmark sudah dilakukan, dan selisih sudah dijelaskan atau diakui
sebagai belum dipahami.
- [ ] Pertanyaan wajib jalur sudah dijawab dalam draf.


## 4.5 Minggu 4: Replikasi, penulisan akhir, simposium

Tujuan. Memeriksa analisis satu sama lain, memperbaiki, menulis versi akhir, dan mempresentasikan.
Pertemuan 7 (sesi replikasi).

 Kelompok replikator menjalankan notebook kelompok yang direplikasi, memeriksa angka
kunci, dan menghitung ulang satu angka secara independen (Bab 12).
 Laporan replikasi 1 halaman diserahkan di akhir sesi atau paling lambat 24 jam kemudian.
 Kelompok yang direplikasi memperbaiki masalah yang ditemukan.

Pertemuan 8 (mini-simposium).
 Poster dan tanya jawab (Bab 11), diakhiri dengan sesi “Komite Nobel mini”.
 Format dapat berupa satu sesi poster dua ronde atau dua sesi presentasi lisan, sesuai
keputusan dosen.

Pengumpulan akhir (H+1 setelah simposium). Laporan akhir, notebook akhir, log kerja,
refleksi individu, dan penilaian sejawat.
Tonggak M4 dan Gerbang G4 (siap dikumpulkan).
- [ ] Semua masukan dari replikator sudah ditanggapi (diperbaiki atau dijelaskan mengapa
tidak).
- [ ] Laporan akhir memenuhi daftar periksa Lampiran G.
- [ ] Notebook akhir dibekukan ulang dengan label versi baru dan perubahan dari v1 dicatat.
- [ ] Semua anggota sudah mengisi refleksi dan penilaian sejawat.


# 5 Primer Fisika

Bab ini bukan pengganti kuliah. Tujuannya memberi Anda bekal minimum agar setiap langkah
analisis memiliki makna fisis. Perhitungan kecil di dalamnya sengaja dibiarkan terbuka agar
dapat Anda ulangi.


## 5.1 Neutrino dalam Model Standar

Ada tiga flavor neutrino (νe , νµ , ντ ) beserta antipartikelnya. Neutrino tidak bermuatan listrik
dan tidak merasakan gaya kuat, sehingga ia hanya berinteraksi lewat interaksi lemah (dan
gravitasi). Dua jenis proses penting bagi detektor:
 Arus bermuatan (pertukaran W ± ): νℓ + N → ℓ + X. Neutrino berubah menjadi lepton
bermuatan dengan flavor yang sama, dan inti N pecah menjadi kumpulan hadron X.
 Arus netral (pertukaran Z 0 ): ν +N → ν +X. Neutrino tetap neutrino dan hanya hadron
X yang meninggalkan jejak.

Penampang lintang interaksi neutrino-nukleon naik terhadap energi. Pada energi sekitar PeV
nilainya berorde 10−33 cm2 (ambil nilai tepat dari tabel pustaka dan sitasi). Panjang interaksi
dalam satuan kerapatan kolom adalah
λint =

1
σNA

13

[g cm−2 ],

(1)

dan peluang neutrino lolos melewati kerapatan kolom X adalah e−X/λint .
Contoh hitungan. Untuk σ = 10−33 cm2 , diperoleh λint = 1/(10−33 × 6,022 × 1023 ) ≈ 1,7 ×
109 g cm−2 . Kerapatan kolom sepanjang diameter Bumi berorde 1010 g cm−2 , sehingga X/λint ∼
6 dan peluang lolos sekitar e−6 ≈ 0,0025. Pada energi PeV, Bumi hampir buram bagi neutrino.
Konsekuensinya penting untuk pembacaan peta langit dan luas efektif (Jalur B).


## 5.2 Cahaya Cherenkov dan deteksi

Partikel bermuatan dengan kecepatan β = v/c di medium berindeks bias n memancarkan cahaya
Cherenkov bila β > 1/n, dengan sudut terhadap arah geraknya
cos θc =

1
.
nβ

(2)

Jumlah foton per satuan panjang lintasan dan panjang gelombang mengikuti rumus FrankTamm,
d2 N
2πα
= 2 sin2 θc .
(3)
dx dλ
λ
Contoh hitungan. Untuk es dengan n ≈ 1,31 dan β ≈ 1, cos θc = 1/1,31 ≈ 0,763 sehingga
p
θc ≈ 40◦ . Ambang kecepatan adalah βth = 1/n ≈ 0,763, atau γth = 1/ 1 − 1/n2 ≈ 1,55.
Untuk muon (mµ c2 = 105,7 MeV) ambang energi totalnya sekitar γth mµ c2 ≈ 0,16 GeV.
IceCube memasang sekitar 5000 sensor optik pada 86 string di kedalaman es kutub, dengan
volume instrumen sekitar satu kilometer kubik. Sensor merekam waktu dan jumlah foton. Dari
pola tiba foton, perangkat lunak merekonstruksi arah dan energi. Ada tiga topologi utama.
 Track: jejak panjang muon dari νµ arus bermuatan. Arahnya sangat baik (orde sekitar satu derajat atau lebih baik pada energi tinggi), tetapi energi neutrino hanya dapat
diperkirakan karena muon dapat berasal dari interaksi di luar detektor.
 Cascade: gumpalan cahaya hampir bulat dari interaksi νe arus bermuatan, arus netral,
dan sebagian ντ . Energi terukur dengan baik karena seluruh energi diendapkan di detektor,
tetapi arahnya jauh lebih kasar.
 Double bang: dua cascade yang dipisahkan jejak pendek dari ντ pada energi sangat
tinggi.

Karena itu, ada dua kuantitas energi yang tidak boleh dicampuradukkan: energi sejati neutrino
Eν , dan energi terekonstruksi atau terdeposit yang terukur. Pemetaan di antara keduanya
dijelaskan oleh matriks respons detektor.


## 5.3 Fluks latar dan fluks astrofisika

 Muon atmosfer (bukan neutrino). Sinar kosmik yang menabrak atmosfer menghasilkan
muon dalam jumlah sangat besar yang menembus es dari atas. Latar ini mendominasi
langit selatan. Neutrino yang datang dari bawah (belahan utara) sudah disaring oleh
Bumi.

 Neutrino atmosfer. Dihasilkan dari peluruhan pion dan kaon (komponen konvensional)
serta, pada energi lebih tinggi, dari peluruhan hadron berat (komponen prompt). Spektrumnya jauh lebih curam daripada spektrum astrofisika: kira-kira E −3,7 pada energi
tinggi.
 Neutrino astrofisika. Spektrumnya lebih datar sehingga menang atas latar atmosfer
pada energi tinggi. Sinyal pada energi tinggi (TeV ke atas) karena itu lebih mudah
dibedakan.

Fluks sering dimodelkan sebagai hukum pangkat,
 −γ
E
Φ(E) = Φ0
,
E0

(4)

dengan Φ0 normalisasi pada energi acuan E0 dan γ indeks spektral. Jumlah event yang diharapkan dari sumber dengan fluks Φ adalah
Z
Nexp = T Aeff (E, δ) Φ(E) dE,
(5)
dengan T lama waktu pengamatan dan Aeff luas efektif detektor. Luas efektif bukan luas
fisik detektor: ia menggabungkan peluang neutrino berinteraksi, peluang event terdeteksi, dan
peluang lolos seleksi.


## 5.4 Dari mana neutrino astrofisika berasal

Sinar kosmik (proton dan inti) dipercepat di sumber kosmik. Di sana mereka bertabrakan
dengan gas (proses pp) atau dengan foton (proses pγ) dan menghasilkan pion:
pp :

p + p → π ± , π 0 + X,

pγ :

+

p + γ → ∆ → nπ

+

(6)
0

atau p π .

(7)

Pion bermuatan meluruh menjadi neutrino, π + → µ+ + νµ , lalu µ+ → e+ + νe + ν̄µ , sedangkan
pion netral meluruh menjadi dua foton, π 0 → γγ. Hubungan ini mengikat neutrino dan sinar
gamma dari sumber yang sama dan menjadi dasar astronomi multi-messenger. Perbandingan
flavor di sumber dari rantai peluruhan pion adalah kira-kira νe : νµ : ντ = 1 : 2 : 0. Setelah menempuh jarak kosmik, osilasi mengubahnya mendekati 1 : 1 : 1 di Bumi (lihat subbab
berikutnya).
Perbedaan penting: proses pp menghasilkan neutrino dan antineutrino dalam jumlah kira-kira
sama, sedangkan pγ didominasi π + sehingga komposisi ν̄e berbeda. Karena itu, pengamatan antineutrino elektron (resonansi Glashow) berpotensi membantu membedakan kedua mekanisme.


## 5.5 Osilasi neutrino

Keadaan flavor adalah superposisi keadaan massa, dihubungkan matriks PMNS U . Untuk dua
flavor, peluang νµ bertahan sebagai νµ setelah menempuh jarak L dengan energi E adalah


∆m2 [eV2 ] L [km]
2
2
P (νµ → νµ ) = 1 − sin 2θ sin 1,267
.
(8)
E [GeV]
Untuk neutrino atmosfer, ∆m2 ≈ 2,5 × 10−3 eV2 dan sin2 2θ mendekati satu.

Contoh hitungan. Penurunan pertama peluang bertahan (dip) terjadi saat argumen sinus bernilai π/2, yaitu L/E ≈ π/(2×1,267×2,5×10−3 ) ≈ 496 km/GeV. Untuk neutrino yang menempuh
hampir seluruh diameter Bumi (L ≈ 12 700 km), dip terjadi pada E ≈ 26 GeV.
Panjang lintasan dari titik produksi di atmosfer ke detektor bergantung pada sudut zenit θz :
q
2 cos2 θ + 2R h + h2 − R cos θ ,
L(θz ) = R⊕
(9)
z
⊕
⊕
z
dengan R⊕ = 6371 km dan h ketinggian rata-rata produksi (sekitar 15 km). Neutrino naik dari
bawah memiliki cos θz < 0.
P
Untuk jarak astrofisika, osilasi merata sehingga peluang transisi menjadi Pαβ = i |Uαi |2 |Uβi |2 ,
yang menghasilkan komposisi mendekati 1 : 1 : 1 dari sumber 1 : 2 : 0.


## 5.6 Resonansi Glashow

Antineutrino elektron berenergi tertentu dapat bertumbukan dengan elektron di medium dan
membentuk boson W − secara resonan: ν̄e + e− → W − → semua keadaan akhir. Energi pusat
2 , sehingga
massa kuadrat adalah s = m2e + 2me Eν ≈ 2me Eν . Resonansi terjadi saat s = MW
Eres =

2
MW
(80,4 GeV)2
≈
≈ 6,3 PeV.
2me
2 × 0,511 × 10−3 GeV

(10)

Lebar resonansi mengikuti lebar W , ΓW ≈ 2,1 GeV, sehingga ∆E/E ≈ ΓW /MW ≈ 2,6%. Pada
puncak, pendekatan Breit-Wigner memberi
σpuncak ≈ g

16π
2 Bmasuk Bkeluar ,
MW

(11)

dengan g = 3/2 (hanya satu keadaan helisitas neutrino), Bmasuk ≈ 0,107 (nilai PDG sekitar
10,7%; nisbah cabang W → eν̄e ), dan Bkeluar = 1 bila semua keadaan akhir dihitung. Hasilnya
berorde 5 × 10−31 cm2 (setelah konversi 1 GeV−2 = 3,894 × 10−28 cm2 ). Bandingkan dengan
nilai dari literatur dan sitasi sumbernya.


# 6 Primer Statistik


## 6.1 Data event sebagai proses Poisson

Event neutrino yang terdeteksi adalah kejadian acak yang jarang. Jumlah event pada suatu bin,
daerah langit, atau jendela waktu mengikuti distribusi Poisson dengan nilai harapan µ:
P (n | µ) =

µn e−µ
.
n!

(12)

Pada jumlah kecil, pendekatan Gaussian dapat menyesatkan. Gunakan likelihood Poisson, bukan
χ2 Gaussian, ketika banyak bin berisi hanya sedikit event.


## 6.2 Estimasi latar dengan scrambling

IceCube berada di Kutub Selatan, sehingga rotasi Bumi menyapu langit melewati detektor
secara seragam dalam right ascension (RA) bila waktu pengamatan lebih dari sekitar sehari.

Akibatnya, distribusi event latar bergantung pada deklinasi δ tetapi tidak pada RA. Ini memberi
cara sederhana mengestimasi latar langsung dari data: acak RA event (RA → bilangan seragam
di [0◦ , 360◦ )) dengan mempertahankan δ, energi, dan galat sudut. Hasilnya adalah “dunia tanpa
sinyal” yang tetap memuat sifat instrumen.
Kerapatan latar per steradian pada deklinasi δ diperkirakan dari histogram data dalam sin δ:
B(δ) =

h(sin δ)
,
2π

(13)

dengan h densitas peluang terhadap sin δ pada [−1, 1] (ternormalisasi satu). Faktor 2π muncul
karena dΩ = dα d(sin δ) dan latar seragam di RA.


## 6.3 Likelihood pencarian sumber titik

Untuk sumber pada posisi tertentu, setiap event i diperlakukan sebagai berasal dari sinyal
dengan peluang ns /N atau dari latar dengan peluang 1 − ns /N :
L(ns ) =

N h
Y
ns
i=1


ns  i
Si + 1 −
Bi .
N
N

(14)

Di sini N jumlah total event, ns jumlah event sinyal (parameter bebas, ns ≥ 0), Si kerapatan
peluang sinyal, dan Bi kerapatan peluang latar untuk event i.
Tingkat minimum (hanya posisi). Sinyal dimodelkan sebagai sebaran Gaussian dua dimensi
di sekitar sumber dengan lebar sama dengan galat sudut event σi (dalam radian):


ψi2
1
exp − 2 ,
(15)
Si =
2πσi2
2σi
dengan ψi jarak sudut event ke sumber. Jarak sudut dihitung dari
cos ψ = sin δ1 sin δ2 + cos δ1 cos δ2 cos(α1 − α2 ).

(16)

Perhatikan definisi galat sudut di README (apakah satu sigma, ataukah radius penampung
50%). Kesalahan di sini mengubah Si secara sistematis.
Tingkat lanjut (posisi dan energi). Tambahkan faktor energi: Si → Siposisi Sienergi (γ) dan
Bi → Biposisi Bienergi . Kerapatan energi sinyal bergantung pada indeks spektral γ dan respons
detektor; kerapatan energi latar diambil dari data. Dengan γ sebagai parameter bebas kedua,
L(ns , γ) dimaksimalkan terhadap keduanya.
Test statistic. Bandingkan hipotesis ada sinyal dengan hipotesis tanpa sinyal:
TS = 2 ln

L(n̂s )
.
L(ns = 0)

(17)

Trik komputasi. Event yang jauh dari sumber memiliki Si ≈ 0. Dengan memisahkan event
dekat dan jauh,




X
L(ns )
ns Si
ns 
ln
=
ln 1 +
− 1 + (N − Ndekat ) ln 1 −
.
(18)
L(0)
N Bi
N
i ∈ dekat

Dengan rumus ini, hanya event dalam radius beberapa derajat (sekitar tiga kali galat sudut
terbesar) yang perlu dihitung secara rinci.


## 6.4 Distribusi TS, p-value, dan sigma

Distribusi TS di bawah hipotesis tanpa sinyal tidak boleh diasumsikan, tetapi diperoleh dari
pseudo-experiment: acak data (scrambling RA), hitung TS, ulangi M kali. Dengan k pseudoexperiment yang memiliki TS ≥ TSobs ,
p=

k+1
.
M +1

(19)

Tambahan satu pada pembilang dan penyebut adalah konvensi konservatif agar p tidak pernah
nol. Bila k = 0, laporkan p < 1/M dan jangan menyebutnya nol. Ubah p menjadi signifikansi
satu sisi dengan Z = Φ−1 (1 − p) (di Python: scipy.stats.norm.isf(p)).
Signifikansi (satu sisi)

p-value

2σ
3σ
4σ
5σ

2,3 × 10−2
1,35 × 10−3
3,2 × 10−5
2,9 × 10−7

Pemeriksaan kewarasan. Untuk satu parameter dengan batas ns ≥ 0, kira-kira separuh pseudoexperiment seharusnya menghasilkan n̂s = 0 dan TS = 0. Distribusi TS asimtotik berbentuk
campuran 12 χ20 + 12 χ21 (teorema Wilks pada kondisi batas). Pendekatan ini baik bila event latar
di sekitar sumber cukup banyak. Bila hanya ada puluhan event dalam radius pencarian, fraksi
TS = 0 dapat mencapai 0,5 sampai 0,6 dan ekor distribusi sedikit lebih rendah; itulah alasan
p-value dihitung dari pseudo-experiment, bukan dari χ2 . Jika distribusi Anda sangat berbeda
dari itu, periksa kode sebelum mempercayai hasil.


## 6.5 Trial factor

Bila Anda memeriksa banyak sumber atau banyak lokasi, peluang mendapat satu hasil besar
secara kebetulan naik. Signifikansi pra-trial (untuk satu lokasi yang sudah ditentukan sebelum
melihat data) harus dibedakan dari signifikansi pasca-trial (memperhitungkan semua lokasi yang
diperiksa). Caranya: pada setiap pseudo-experiment, ambil TS maksimum di seluruh lokasi
(atau seluruh sumber katalog), lalu bandingkan TS pengamatan maksimum Anda dengan distribusi itu.
Aturan penting: sumber yang dipilih setelah melihat data adalah bagian dari “trial”. Hanya
sumber yang ditetapkan sebelum melihat data yang boleh dilaporkan dengan p-value pra-trial.


## 6.6 Ketidakpastian

 Profil likelihood. Untuk satu parameter, rentang tempat 2[ln Lmax − ln L(ns )] ≤ 1
memberi interval sekitar 68%, dan ≤ 2,71 memberi sekitar 90%. Dekat batas ns = 0,
pendekatan ini kurang akurat dan perlu diperiksa dengan pseudo-experiment.
 Bootstrap. Ambil ulang sampel dengan pengembalian dari data (atau dari bin), jalankan
ulang analisis, dan baca sebaran parameter. Cocok untuk fit spektrum pada data yang
di-bin.

 Kepekaan terhadap pilihan analisis. Variasikan satu pilihan sekaligus (radius pencarian, jumlah bin, seleksi) dan laporkan seberapa besar hasil bergeser. Ini bukan ketidakpastian statistik, tetapi bagian dari kejujuran analisis.


## 6.7 Sensitivitas dan discovery potential

Dua besaran standar menyatakan seberapa kecil fluks yang dapat dideteksi analisis:
 Sensitivitas: fluks sumber Φ yang membuat 90% pseudo-experiment berisi sinyal tersuntik memiliki TS lebih besar daripada median TS dari pseudo-experiment tanpa sinyal.
 Discovery potential: fluks yang membuat 50% pseudo-experiment dengan sinyal tersuntik memiliki signifikansi 5σ (pra-trial atau pasca-trial; sebutkan yang mana).

Cara kerjanya: untuk setiap kandidat nilai ns tersuntik, ganti sejumlah event acak dengan
event yang disebar di sekitar sumber sesuai respons sudut, hitung TS, ulangi, lalu cari ns yang
memenuhi kriteria, dan terakhir ubah ns menjadi fluks lewat luas efektif.


## 6.8 Kesalahan statistik yang sering terjadi

1. Memilih sumber, radius, atau seleksi setelah melihat hasil, lalu melaporkan p-value pratrial.
2. Melaporkan “3σ” tanpa menyebut satu sisi atau dua sisi, dan pra- atau pasca-trial.
3. Mengasumsikan distribusi TS sebagai χ2 tanpa memeriksa dengan pseudo-experiment.
4. Memakai likelihood Gaussian pada bin dengan hitungan kecil atau nol.
5. Mengabaikan batas fisis (ns ≥ 0, fluks ≥ 0) sehingga interval kepercayaan memasuki
daerah negatif.
6. Menyimpulkan “terbukti” dari satu hasil statistik. Bahasa yang benar: “konsisten dengan”, “bukti sebesar”, “tidak ditemukan bukti”.


# 7 Data dan Lingkungan Komputasi


## 7.1 Dataset yang tersedia

Seluruh dataset berikut dirilis publik oleh kolaborasi IceCube. Isi, nama kolom, dan satuan
dapat berbeda antar rilis. Selalu baca README tiap rilis sebelum menghitung apa
pun.

Dataset

Jalur

Isi dan catatan

All-sky point-source
2008 sampai 2018 (10
tahun)

A, B

IceTracks-DR2 (2008
sampai 2022,
14
tahun)
Rilis NGC 1068

A,
B
(lanjut)

Kandidat neutrino berjenis track antara April 2008 dan
Juli 2018, satu berkas per musim pengamatan (sekitar
satu tahun), serta luas efektif dan matriks respons terbinning untuk muon neutrino per musim. Dirancang untuk
pencarian sumber titik.
Perpanjangan data track menjadi 14 tahun dengan kalibrasi dan seleksi diperbarui. Pilihan untuk tingkat lanjut.
Periksa format sebelum memakainya.
Data masukan dan skrip Python untuk mereproduksi
hasil utama dan lima gambar paper tentang NGC 1068
(arsip sekitar 369 MB). Dipakai sebagai kunci validasi.
High-Energy Starting Events: event yang dimulai di
dalam detektor. Untuk fluks difus.
Katalog alert track IceCube.
Data titik sumber terkait pengamatan TXS 0506+056
(publikasi Science 2018).
Sampel neutrino atmosfer berstatistik tinggi untuk studi
osilasi.
Data terkait kandidat pertama peristiwa resonansi
Glashow.

A1

HESE 7,5 tahun dan
12 tahun
ICECAT-1
Data TXS 0506+056

C

Sampel
osilasi
3
tahun
Kandidat resonansi
Glashow

E1

D1
D2, A2

E2

Tautan resmi (periksa tanggal akses dan versi):
 Portal data IceCube: https://icecube.wisc.edu/science/data
 10-year point source: https://icecube.wisc.edu/science/data/PS-IC40-IC86_VII
 Arsip HEASARC (dapat di-query menurut posisi, energi, waktu): https://heasarc.
gsfc.nasa.gov/W3Browse/icecube/icecubepsc.html
 Rilis NGC 1068: https://icecube.wisc.edu/data-releases/2022/11/evidence-forneutrino-emission-from-the-nearby-active-galaxy-ngc-1068
 Dokumen pendamping rilis 10 tahun: arXiv:2101.09836
 IceTracks-DR2: arXiv:2605.19040

Pertanyaan tentang data dapat dikirim ke data@icecube.wisc.edu, tetapi lakukan hanya setelah Anda membaca README dan dokumen pendamping dengan teliti dan setelah berkonsultasi
dengan dosen.


## 7.2 Batasan penggunaan yang harus dipahami

 Data titik sumber 10 tahun dibuat untuk pencarian sumber titik dan tidak untuk analisis
spektrum difus.
 Data rilis ini tidak boleh digabung dengan rilis IceCube lain karena menggantikan rilis
sebelumnya dengan format baku.

 Rilis publik memuat respons detektor terbinning, bukan simulasi lengkap. Akibatnya
analisis publik secara umum kurang sensitif daripada analisis internal kolaborasi (lihat
pertanyaan wajib pada Bab 9).
 Ikuti format sitasi yang tertera pada halaman tiap rilis. Contoh yang tertera pada rilis
NGC 1068: IceCube Collaboration (2022), Evidence for neutrino emission from the nearby
active galaxy NGC 1068, dataset, DOI 10.21234/03fq-rh11.


## 7.3 Mengelola data

Struktur folder yang disarankan untuk setiap kelompok:
proyek-<kode-kelompok>/
README.md
requirements.txt
data/raw/
data/processed/
notebooks/
src/
results/figures/
results/tables/
logs/
report/

(ringkasan, cara menjalankan, versi data)
(hasil pip freeze)
(data mentah, tidak diubah)
(data hasil olahan)
(notebook berurutan: 01_, 02_, ...)
(fungsi yang dipakai ulang)
(gambar yang dihasilkan kode)
(angka dan tabel yang dihasilkan kode)
(data-quality log, log kerja)
(draf laporan, poster)

Catat untuk setiap berkas data mentah: sumber (URL atau DOI), tanggal unduh, ukuran,
dan checksum SHA-256. Checksum memungkinkan kelompok replikator memastikan mereka
memakai berkas yang identik.
sha256sum data/raw/*.csv > logs/checksum_data_mentah.txt

Atur berkas mentah menjadi hanya-baca agar tidak terubah secara tidak sengaja. Dosen akan
membagikan salinan data lewat LMS atau drive kelas agar tidak bergantung pada kecepatan
unduh masing-masing.


## 7.4 Lingkungan Python

Perangkat yang dipakai: Python 3.10 atau lebih baru dengan numpy, scipy, pandas, astropy,
matplotlib, dan Jupyter. Opsional untuk jalur A dan tingkat lanjut: SkyLLH, yang
dikembangkan untuk analisis sumber titik dan memiliki ekstensi untuk data publik 10 tahun
(arXiv:2308.12733).
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install numpy scipy pandas astropy matplotlib jupyter
pip freeze > requirements.txt

Semua anggota harus memakai versi paket yang sama. Cetak versi paket di sel pertama setiap
notebook:
import sys, numpy, scipy, pandas, astropy, matplotlib
print(sys.version)

for m in (numpy, scipy, pandas, astropy, matplotlib):
print(m.__name__, m.__version__)


## 7.5 Membaca README dengan benar (Gerbang 0)

Sebelum menulis kode, jawab pertanyaan berikut dari README dan dokumen pendamping,
dan catat jawabannya di data-quality log.
No

Pertanyaan

1

Berapa berkas, apa pembagiannya (per musim, per periode), dan berapa baris tiap
berkas?
Apa nama dan satuan tiap kolom? (posisi dalam derajat atau radian? energi dalam
GeV atau log10 GeV? waktu dalam MJD?)
Apa makna kolom galat sudut? (satu sigma, radius penampung 50%, atau lainnya?)
Apakah energi yang tercantum adalah energi sejati neutrino, energi terekonstruksi
muon, atau energi terdeposit?
Sistem koordinat apa yang dipakai (ekuatorial J2000? zenit dan azimut detektor?)
Satuan luas efektif (cm2 atau m2 ) dan definisi bin energi (energi sejati) dan deklinasi?
Apakah ada keterbatasan penggunaan yang dinyatakan (misalnya tidak untuk analisis difus, tidak boleh digabung dengan rilis lain)?
Apakah ada skrip, hasil acuan, atau angka benchmark yang dapat dipakai sebagai
validasi?

2
3
4
5
6
7
8


# 8 Pipeline Inti Langkah demi Langkah

Semua kelompok menjalankan tujuh langkah yang sama. Kerangka kode di bab ini adalah titik
awal, bukan jawaban jadi. Nama kolom di dalam kode hanyalah contoh; sesuaikan dengan
README. Anda wajib memahami setiap baris yang Anda pakai dan mengujinya sendiri.


## 8.1 Langkah 1: Akuisisi dan audit data

Tujuan. Mengetahui persis apa isi data sebelum dianalisis.
Kerjakan.
1. Muat semua berkas dan gabungkan, dengan kolom penanda musim atau periode.
2. Periksa jumlah baris, rentang nilai tiap kolom, nilai hilang, dan duplikat.
3. Uji batas fisis (RA di [0◦ , 360◦ ), deklinasi di [−90◦ , 90◦ ], energi positif, galat sudut positif).
4. Hitung ringkasan per musim: jumlah event, rentang waktu, median galat sudut, median
energi.
5. Tulis temuan di data-quality log (Lampiran D).
import numpy as np
import pandas as pd

from pathlib import Path
# CONTOH nama kolom. VERIFIKASI di README rilis Anda.
KOLOM = ["mjd", "log10E", "ang_err", "ra", "dec", "azi", "zen"]
frames = []
for f in sorted(Path("data/raw/events").glob("*.csv")):
d = pd.read_csv(f, sep=r"\s+", comment="#", header=None, names=KOLOM)
d["musim"] = f.stem
frames.append(d)
ev = pd.concat(frames, ignore_index=True)
print(ev.shape)
print(ev.describe())
print(ev.isna().sum())
print("duplikat:", ev.duplicated(subset=["mjd", "ra", "dec"]).sum())
assert ev["ra"].between(0.0, 360.0).all()
assert ev["dec"].between(-90.0, 90.0).all()
print(ev.groupby("musim").agg(n=("ra", "size"),
mjd_min=("mjd", "min"), mjd_max=("mjd", "max"),
galat_median=("ang_err", "median")))

Jebakan umum. Salah mengira satuan (derajat atau radian, GeV atau log10 GeV); menggabungkan berkas dengan format berbeda; membuang event “aneh” tanpa mencatatnya.


## 8.2 Langkah 2: Transformasi dan visualisasi

Tujuan. Mengubah data menjadi bentuk yang dipakai analisis dan melihatnya dengan mata.
Kerjakan.
1. Hitung koordinat galaktik (l, b) dari (RA, δ).
2. Buat histogram energi (sumbu log), distribusi sin δ, dan peta langit event.
3. Periksa apakah distribusi RA seragam (uji sederhana atau visual).
4. Simpan semua gambar dari kode ke results/figures/.
from astropy.coordinates import SkyCoord
import astropy.units as u
import matplotlib.pyplot as plt
c = SkyCoord(ra=ev["ra"].values * u.deg, dec=ev["dec"].values * u.deg, frame="icrs")
ev["l"] = c.galactic.l.deg
ev["b"] = c.galactic.b.deg
# Peta langit (proyeksi Mollweide). Catat konvensi sumbu RA yang Anda pilih.
fig = plt.figure(figsize=(8, 4))
ax = fig.add_subplot(111, projection="mollweide")
x = np.radians(((ev["ra"].values + 180.0) % 360.0) - 180.0)
y = np.radians(ev["dec"].values)
ax.scatter(x, y, s=0.2)
ax.grid(True)

fig.savefig("results/figures/peta_langit.png", dpi=200)

Jebakan umum. Lupa konvensi arah RA pada peta; mengira Mollweide mempertahankan
jarak sudut; menyimpan gambar tanpa label sumbu dan satuan.


## 8.3 Langkah 3: Estimasi latar

Tujuan. Membangun kerapatan latar B(δ) dan prosedur pengacakan RA.
def bangun_bkg_pdf(dec_deg, nbin=40):
"""Kerapatan latar per steradian sebagai fungsi deklinasi (seragam di RA)."""
s = np.sin(np.radians(dec_deg))
h, tepi = np.histogram(s, bins=nbin, range=(-1.0, 1.0), density=True)
def B(dec_query_deg):
sq = np.sin(np.radians(dec_query_deg))
idx = np.clip(np.digitize(sq, tepi) - 1, 0, nbin - 1)
return h[idx] / (2.0 * np.pi)
return B
B = bangun_bkg_pdf(ev["dec"].values)
# Satu realisasi data teracak (tanpa sinyal)
rng = np.random.default_rng(42)
ra_acak = rng.uniform(0.0, 360.0, size=len(ev))

Catatan: pilih jumlah bin dan uji kepekaan hasil terhadap pilihan itu. Bila data terdiri dari
beberapa musim dengan konfigurasi detektor berbeda, putuskan dan justifikasi apakah B(δ)
dibuat per musim atau gabungan.


## 8.4 Langkah 4: Inferensi statistik

Tujuan. Menghitung TS, distribusinya di bawah hipotesis tanpa sinyal, p-value, dan signifikansi.
from scipy.optimize import minimize_scalar
from scipy.stats import norm
def angsep(ra1, dec1, ra2, dec2):
"""Jarak sudut dalam derajat. Semua masukan dalam derajat."""
r1, d1 = np.radians(ra1), np.radians(dec1)
r2, d2 = np.radians(ra2), np.radians(dec2)
c = np.sin(d1) * np.sin(d2) + np.cos(d1) * np.cos(d2) * np.cos(r1 - r2)
return np.degrees(np.arccos(np.clip(c, -1.0, 1.0)))
def bangun_dlogL(ra, dec, sig_deg, src_ra, src_dec, B, radius=5.0):
"""Fungsi ln L(ns) - ln L(0) untuk likelihood posisi saja."""
N = len(ra)
psi = angsep(ra, dec, src_ra, src_dec)
dekat = psi < radius
Nd = int(dekat.sum())
sig = np.radians(sig_deg[dekat])

S = np.exp(-np.radians(psi[dekat]) ** 2 / (2.0 * sig ** 2)) / (2.0 * np.pi * sig
** 2)
rasio = S / B(dec[dekat])
def dlogL(ns):
x = ns / N
return np.sum(np.log1p(x * (rasio - 1.0))) + (N - Nd) * np.log1p(-x)
return dlogL, Nd
def ts_spasial(ra, dec, sig_deg, src_ra, src_dec, B, radius=5.0):
dlogL, Nd = bangun_dlogL(ra, dec, sig_deg, src_ra, src_dec, B, radius)
if Nd == 0:
return 0.0, 0.0
hasil = minimize_scalar(lambda n: -dlogL(n), bounds=(0.0, float(Nd)), method="
bounded")
ts = 2.0 * dlogL(hasil.x)
if ts < 1e-9:
return 0.0, 0.0
return ts, hasil.x
def pseudo_ts(ev, src_ra, src_dec, B, M=1000, seed=42, radius=5.0):
rng = np.random.default_rng(seed)
dec = ev["dec"].values
sig = ev["ang_err"].values
out = np.empty(M)
for k in range(M):
ra_acak = rng.uniform(0.0, 360.0, size=len(dec))
out[k], _ = ts_spasial(ra_acak, dec, sig, src_ra, src_dec, B, radius)
return out
# p-value dan signifikansi (satu sisi)
# ts_obs, ns_hat = ts_spasial(ev["ra"].values, ev["dec"].values, ev["ang_err"].values
, RA_SUMBER, DEC_SUMBER, B)
# ts_bkg = pseudo_ts(ev, RA_SUMBER, DEC_SUMBER, B, M=1000)
# p = (np.sum(ts_bkg >= ts_obs) + 1) / (len(ts_bkg) + 1)
# z = norm.isf(p)

Uji wajib pada data tiruan sebelum memakai data nyata. Bangun data tanpa sinyal
dengan latar isotropik, jalankan pseudo ts, dan periksa bahwa kira-kira separuh nilai TS sama
dengan nol (0,5 sampai 0,6 wajar bila event dekat sumber hanya puluhan) dan sisanya mengikuti
ekor yang masuk akal. Kemudian suntikkan sinyal buatan dan pastikan TS naik.
def data_tiruan(N=100000, seed=1):
rng = np.random.default_rng(seed)
ra = rng.uniform(0.0, 360.0, N)
dec = np.degrees(np.arcsin(rng.uniform(-1.0, 1.0, N)))
# isotropik
ang_err = rng.uniform(0.3, 1.5, N)
return pd.DataFrame({"ra": ra, "dec": dec, "ang_err": ang_err})
def suntik_sinyal(rng, ev, n_inj, src_ra, src_dec):
"""Ganti n_inj event acak dengan event sinyal yang disebar di sekitar sumber
(pendekatan bidang singgung; cukup untuk uji kewarasan)."""
ev2 = ev.copy()
idx = rng.choice(len(ev2), size=n_inj, replace=False)

sig = ev2["ang_err"].values[idx]
dx = rng.normal(0.0, sig)
dy = rng.normal(0.0, sig)
ev2.loc[ev2.index[idx], "dec"] = src_dec + dy
ev2.loc[ev2.index[idx], "ra"] = (src_ra + dx / np.cos(np.radians(src_dec))) %
360.0
return ev2

Fit Poisson pada data terbin (dipakai terutama Jalur C dan E1):
from scipy.optimize import minimize
def nll_poisson(theta, n_obs, model):
mu = np.clip(model(theta), 1e-12, None)
return np.sum(mu - n_obs * np.log(mu))
def deviance(n_obs, mu):
mu = np.clip(mu, 1e-12, None)
n_safe = np.where(n_obs > 0, n_obs, 1.0)
return 2.0 * np.sum(mu - n_obs + np.where(n_obs > 0, n_obs * np.log(n_safe / mu),
0.0))
# hasil = minimize(nll_poisson, x0=[...], args=(n_obs, model), method="Nelder-Mead")


## 8.5 Langkah 5: Ketidakpastian

Tujuan. Menyatakan seberapa pasti hasil Anda.
def profil_ns(dlogL, ns_hat, ns_max, ambang=1.0, n=2001):
"""Rentang ns dengan 2*(lnL_max - lnL(ns)) <= ambang (1.0 kira-kira 68 persen).
"""
grid = np.linspace(0.0, ns_max, n)
ts_grid = 2.0 * (dlogL(ns_hat) - np.array([dlogL(g) for g in grid]))
ok = grid[ts_grid <= ambang]
return float(ok.min()), float(ok.max())

Untuk fit pada data terbin, gunakan bootstrap: ambil ulang bin dengan pengembalian (atau
bangkitkan data Poisson dari model terbaik), jalankan ulang fit, dan laporkan persentil 16 dan
84. Laporkan pula kepekaan terhadap pilihan analisis (radius, jumlah bin, seleksi).


## 8.6 Langkah 6: Validasi

Tujuan. Membandingkan hasil Anda dengan acuan dan menjelaskan selisihnya.
 Susun tabel validasi: kuantitas, nilai kami, nilai acuan, sumber acuan, selisih, penjelasan.
 Acuan dapat berupa angka dalam publikasi, keluaran skrip rilis, atau hasil perhitungan
analitik.
 Bila selisih tidak dapat dijelaskan, katakan demikian dengan jelas. Itu lebih baik daripada
penjelasan yang dikarang.


## 8.7 Langkah 7: Interpretasi fisika

Tujuan. Menghubungkan angka dengan fisika.
Pertanyaan pemandu untuk tiap kelompok: (i) Apa yang ditunjukkan hasil ini tentang asal-usul
neutrino atau sifat partikelnya? (ii) Apa penjelasan alternatif yang konsisten dengan data? (iii)
Pengamatan tambahan apa yang akan memperkuat atau melemahkan kesimpulan? (iv) Apa
batas klaim yang dapat Anda pertahankan?


## 8.8 Pola notebook dan penyimpanan hasil

Susun notebook berurutan: (1) pengantar dan versi, (2) pemuatan dan audit, (3) transformasi,
(4) latar, (5) inferensi, (6) ketidakpastian, (7) validasi, (8) ringkasan angka. Simpan setiap
angka yang akan masuk laporan ke berkas, agar penjamin mutu dapat memeriksanya langsung:
import json
hasil = {"ts_obs": float(ts_obs), "ns_hat": float(ns_hat),
"p_pra_trial": float(p), "sigma": float(z),
"M_pseudo": int(len(ts_bkg)), "seed": 42,
"radius_deg": 5.0, "versi_data": "isi_dengan_label_rilis"}
with open("results/tables/hasil_utama.json", "w") as f:
json.dump(hasil, f, indent=2)


# 9 Panduan Jalur Analisis

Ada lima jalur dan sebelas kelompok. Setiap kelompok membaca subbab jalurnya dan Bab
9.1. Struktur tiap subbab seragam: tujuan, data, tugas bertahap, luaran khusus, pertanyaan
wajib, dan jebakan umum. Tugas bertanda [L] adalah tingkat lanjut. Sisanya adalah tingkat
minimum.


## 9.1 Jalur

Kelompok

Topik

A
B
C
D
E

A1, A2, A3
B1, B2
C1, C2
D1, D2
E1, E2

Pencarian sumber titik (data titik sumber 10 tahun)
Respons detektor dan fluks
Fluks neutrino difus (HESE)
Alert dan domain waktu (ICECAT-1, TXS 0506+056)
Fisika partikel inti: osilasi dan resonansi Glashow

Pertanyaan wajib untuk semua kelompok

Kolaborasi IceCube melaporkan NGC 1068 pada signifikansi 4,2σ pasca-trial (arXiv:2211.09972).
Analisis ulang dengan data publik 10 tahun dan SkyLLH (arXiv:2308.12733) melaporkan hasil
yang kompatibel, tetapi sedikit kurang sensitif, dan penulisnya menghubungkannya dengan binning kasar pada respons detektor (hanya tiga bin deklinasi untuk neutrino induk). Rilis lanjutan
IceTracks-DR2 (arXiv:2605.19040) menyebut binning deklinasi yang kasar sebagai keterbatasan
utama rilis pertama. Angka signifikansi dari makalah-makalah itu tidak boleh Anda anggap
sebagai target; hasil kelompok Anda sendiri yang dilaporkan dan dibandingkan. Jawab dalam
laporan, sesuai jalur Anda:

Informasi apa yang hilang karena respons detektor dirilis dalam bentuk
terbinning, dan bagaimana kehilangan itu tampak pada hasil kelompok
kami?
Jawaban yang baik tidak berhenti pada “karena binning kasar”. Tunjukkan dalam analisis Anda
satu tempat konkret di mana pilihan binning atau penyederhanaan model mengubah angka, dan
ukur seberapa besar perubahannya.


## 9.2 Jalur A: Pencarian Sumber Titik

Data. All-sky point-source 2008 sampai 2018 (satu berkas event per musim, ditambah respons
detektor). Baca juga bagian dokumen rilis yang menjelaskan seleksi event.
Tiga prinsip jalur A.
1. Pra-registrasi. Tulis posisi sumber, radius, dan jumlah bin di rencana analisis sebelum
menghitung TS. Perubahan sesudah melihat hasil harus dilaporkan sebagai perubahan.
2. Dua tingkat. Tingkat minimum memakai likelihood posisi saja (Bab 8). Tingkat lanjut
menambahkan suku energi dengan indeks spektral γ bebas, memakai respons terbinning
dari rilis.
3. Validasi. Rilis menyatakan bahwa sampel memperlihatkan kelebihan kumulatif 3,3σ dari
katalog 110 sumber potensial, terutama didorong oleh NGC 1068, TXS 0506+056, PKS
1424+240, dan GB6 J1542+6129. Gunakan pernyataan ini sebagai arah validasi, bukan
sebagai angka yang harus Anda cocokkan persis.
Posisi perkiraan (verifikasi di SIMBAD atau NED sebelum dipakai): NGC 1068 di sekitar
(RA, δ) = (40,67◦ , −0,01◦ ); TXS 0506+056 di sekitar (77,36◦ , +5,69◦ ). Untuk PKS 1424+240
dan GB6 J1542+6129, ambil koordinat J2000 dari SIMBAD.
A1: NGC 1068
Tujuan. Mencari kelebihan event di sekitar NGC 1068 dan menurunkan jumlah sinyal terbaik,
signifikansi, dan fluks.
Tugas.
1. Langkah 1 dan 2 pipeline (audit, transformasi) untuk semua musim.
2. Bangun B(δ) dan jelaskan pilihan bin serta apakah per musim atau gabungan.
3. Hitung TS pada posisi NGC 1068 dengan likelihood posisi saja. Tentukan radius pencarian
dan alasannya.
4. Jalankan paling sedikit 1000 pseudo-experiment, hitung p-value pra-trial dan signifikansi.
5. Buat peta TS lokal di sekitar NGC 1068 (grid sekitar 0,25◦ dalam ±5◦ ). Di mana TS
maksimum, dan berapa jauh dari posisi NGC 1068?
6. Hitung interval kepercayaan ns dengan profil likelihood.

7. [L] Tambahkan suku energi; fit ns dan γ bersama. Bandingkan TS dan γ̂ dengan tingkat
minimum.
8. [L] Ubah n̂s menjadi normalisasi fluks memakai luas efektif per musim (hubungkan dengan
rumus Nexp di Bab 5).
9. Validasi: bandingkan dengan pernyataan rilis tentang NGC 1068 dan, jika Anda memakai
rilis NGC 1068, dengan skrip dan hasil acuannya.
Luaran khusus. Peta TS lokal; histogram TS dari pseudo-experiment dengan garis TSobs ;
tabel validasi.
Pertanyaan wajib.
 Mengapa TS dari likelihood posisi saja lebih rendah daripada TS yang memakai energi?
Informasi apa yang ditambahkan suku energi?
 Apa arti nilai γ̂ (jika Anda menghitungnya) bagi spektrum sumber? Bandingkan dengan
nilai dalam publikasi dan kutip.
 Bagaimana neutrino dapat diproduksi di lingkungan inti galaksi aktif seperti NGC 1068?
Jawab dengan sitasi, dan bedakan fakta dari hipotesis.

Jebakan umum. Salah definisi galat sudut; radius terlalu kecil sehingga memotong sinyal;
memilih radius sesudah melihat peta; membuat pseudo-experiment dengan seed berulang yang
sama; tidak menyatakan satu atau dua sisi.
A2: TXS 0506+056 dan PKS 1424+240
Tujuan. Menganalisis dua sumber yang ditetapkan sebelum melihat data dan memahami bahwa
signifikansi bergantung pada versi pemrosesan.
Tugas.
1. Tuliskan koordinat kedua sumber dan radius pencarian di rencana analisis sebelum menghitung.
2. Hitung TS, p-value pra-trial, dan signifikansi untuk masing-masing sumber (likelihood
posisi saja, lalu [L] dengan energi).
3. Karena hanya dua sumber, hitung faktor trial untuk dua sumber lewat pseudo-experiment
yang mengambil TS maksimum dari kedua sumber.
4. Telaah dokumen rilis: versi pemrosesan event antara April 2012 dan Mei 2015 diperbarui
dalam rilis ini, dan hal itu diketahui mengubah signifikansi beberapa sumber termasuk
TXS 0506+056. Jelaskan secara kualitatif bagaimana pemrosesan ulang dapat mengubah
TS, lalu ujilah apakah analisis Anda per musim menunjukkan ketidakstabilan serupa.
5. Bandingkan dengan hasil kelompok A1 dan A3 pada tahap replikasi (Bab 12), bukan
sebelumnya.
Luaran khusus. Tabel TS per sumber (pra- dan pasca-trial untuk dua sumber); analisis per
musim dalam bentuk grafik (TS atau n̂s per musim).
Pertanyaan wajib.

 Mengapa signifikansi time-integrated TXS 0506+056 dari data ini dapat berbeda dari
pengamatan 2017 yang dikaitkan dengan satu alert dan kilatan gamma? (Petunjuk: perbedaan pertanyaan statistik yang diajukan.)
 Apa yang dimaksud “trial factor” pada kasus dua sumber, dan mengapa angkanya kecil
di sini tetapi besar pada A3?

Jebakan umum. Menggabungkan data dari rilis lain (dilarang); menyimpulkan “terdeteksi”
dari TS pra-trial tanpa menyebut trial.
A3: Skan seluruh langit
Tujuan. Membuat peta signifikansi lokal seluruh langit, mengidentifikasi hotspot, dan menghitung signifikansi pasca-trial.
Tugas.
1. Tentukan grid pencarian (misalnya langkah 1◦ dalam RA dan dalam δ, dengan |δ| ≲ 85◦ )
dan jelaskan alasan pembatasan dekat kutub.
2. Untuk efisiensi, gunakan pencarian tetangga terdekat dengan cKDTree pada vektor satuan
(lihat kerangka di bawah). Ubah fungsi likelihood agar menerima daftar event dekat dan
jumlah total N .
3. Hitung TS di setiap titik grid dan buat peta signifikansi lokal (− log10 p atau σ lokal).
4. Daftar lima hotspot teratas (RA, δ, TS, p-value lokal). Cocokkan dengan NGC 1068 dan
sumber yang dikenal.
5. Hitung signifikansi pasca-trial: ulangi seluruh skan pada data teracak dan catat TS maksimum tiap realisasi. Karena mahal, ukur dulu waktu satu skan dan susun anggaran waktu.
Gunakan grid yang lebih kasar untuk pseudo-experiment bila perlu, dan jelaskan pilihan
itu.
6. Laporkan p-value pasca-trial dari TS maksimum pengamatan.
from scipy.spatial import cKDTree
def vektor(ra_deg, dec_deg):
ra, dec = np.radians(ra_deg), np.radians(dec_deg)
return np.column_stack([np.cos(dec) * np.cos(ra),
np.cos(dec) * np.sin(ra),
np.sin(dec)])
pohon = cKDTree(vektor(ev["ra"].values, ev["dec"].values))
radius_deg = 5.0
r_chord = 2.0 * np.sin(np.radians(radius_deg) / 2.0)
# untuk satu titik grid (ra0, dec0):
idx_dekat = pohon.query_ball_point(vektor(np.array([ra0]), np.array([dec0]))[0], r=
r_chord)

Luaran khusus. Peta signifikansi seluruh langit; tabel lima hotspot; histogram TS maksimum
dari pseudo-experiment dengan garis TS maksimum pengamatan.

Pertanyaan wajib.
 Mengapa signifikansi pasca-trial jauh lebih kecil daripada signifikansi lokal hotspot terbaik?
 Mengapa peta Anda tampak berbeda antara langit utara dan selatan? Hubungkan dengan
latar muon atmosfer dan penyaringan oleh Bumi (Bab 5).
 Apakah hotspot teratas bertepatan dengan NGC 1068? Apa artinya, dan apa yang tidak
dapat disimpulkan?

Jebakan umum. Menghitung ulang jarak sudut untuk seluruh event di setiap titik grid (terlalu
lambat); membuat pseudo-experiment terlalu sedikit; mengira signifikansi lokal sama dengan
signifikansi pasca-trial.


## 9.3 Jalur B: Respons Detektor dan Fluks

Data. Luas efektif muon neutrino per musim dan matriks respons terbinning dari rilis titik
sumber 10 tahun, plus waktu pengamatan (livetime) dari README atau dokumen rilis. Luas
efektif dirilis dalam bin energi neutrino sejati dan bin deklinasi. Dokumentasi rilis menyatakan
(verifikasi sendiri pada README dan makalah arXiv:2101.09836) bahwa luas efektif dapat
dianggap seragam dalam RA untuk skala waktu lebih dari sehari, dengan variasi terhadap azimut
yang hanya penting untuk skala waktu pendek.
B1: Luas efektif terhadap energi dan deklinasi
Tugas.
1. Muat luas efektif tiap musim. Periksa satuan (cm2 atau m2 ) dan definisi bin energi
serta deklinasi.
2. Gambar Aeff (E) untuk beberapa pita deklinasi dan beberapa musim.
3. Buat peta panas Aeff (E, δ) untuk satu musim konfigurasi penuh.
4. Bandingkan musim konfigurasi awal (misalnya 40 string) dengan konfigurasi penuh pada
energi dan deklinasi yang sama. Hitung rasio dan hubungkan dengan ukuran detektor.
R
P
5. Hitung “eksposur” terintegrasi i Ti Ai (E, δ) E −γ dE untuk γ = 2 dan γ = 3 sebagai
fungsi δ. Bandingkan belahan utara dan selatan.
6. [L] Konvolusikan luas efektif dengan matriks respons untuk mendapat distribusi energi
terekonstruksi yang diharapkan untuk γ = 2 dan γ = 3.
Luaran khusus. Peta panas; grafik rasio antar konfigurasi; grafik eksposur terhadap sin δ.
Pertanyaan wajib.
 Mengapa Aeff naik terhadap energi pada energi rendah?
 Mengapa pola utara-selatan bergantung pada energi? Hubungkan dengan penyerapan oleh
Bumi (hitungan Bab 5.1) dan seleksi untuk menekan muon atmosfer. Apakah data Anda
menunjukkan pola itu?

 Mengapa variasi 10% terhadap azimut dapat diabaikan untuk analisis jangka panjang
tetapi tidak untuk skala waktu pendek?

Jebakan umum. Mencampur satuan; memakai titik tengah bin sebagai tepi bin; ekstrapolasi
di luar rentang energi tabel; menyamakan waktu kalender dengan livetime.
B2: Dari jumlah event ke fluks; sensitivitas
Tugas.
1. Implementasikan Nexp (Φ0 , γ, δ) =
(atau nilai yang Anda justifikasi).

P

i Ti

R

Ai (E, δ) Φ0 (E/E0 )−γ dE dengan E0 = 1 TeV

2. Untuk γ = 2, 2,5, dan 3, ubah nilai ns dari sekitar 5 sampai 100 menjadi Φ0 . Buat tabel
dan grafik.
3. Pada beberapa deklinasi (misalnya −30◦ , 0◦ , +30◦ , +60◦ ), hitung sensitivitas dan discovery potential dengan menyuntikkan sinyal ke data teracak (fungsi di Bab 8) dan memakai
likelihood posisi saja.
4. Gambar sensitivitas (dalam satuan fluks) terhadap sin δ untuk γ = 2 dan γ = 3.
5. [L] Ulangi dengan suku energi dan tunjukkan seberapa besar sensitivitas membaik.
Luaran khusus. Tabel konversi ns → Φ0 ; grafik sensitivitas terhadap sin δ.
Pertanyaan wajib.
 Mengapa sensitivitas untuk γ = 3 lebih buruk daripada γ = 2 pada deklinasi yang sama?
Hubungkan dengan luas efektif pada energi tinggi dan rendah.
 Mengapa sensitivitas likelihood posisi saja lebih lemah daripada analisis yang memakai
energi? Ukur selisihnya bila Anda mengerjakan tingkat lanjut.
 Apa arti satuan fluks yang Anda pakai (misalnya GeV−1 cm−2 s−1 )?

Jebakan umum. Kekeliruan satuan energi pada integrasi; mengintegrasikan di luar rentang
respons; menyuntikkan sinyal tanpa mengganti event latar sehingga N berubah.


## 9.4 Jalur C: Fluks Neutrino Difus (HESE)

Data. HESE 7,5 tahun atau 12 tahun (kelompok boleh berbeda pilihan; kedua kelompok jalur C
sebaiknya memakai rilis yang sama agar dapat direplikasi). Gerbang 0 menentukan: periksa
README apakah tersedia event (energi terdeposit, topologi, arah, waktu), luas efektif atau
simulasi, serta ekspektasi latar atmosfer. Bila ekspektasi latar atau luas efektif tidak tersedia,
gunakan rencana cadangan di tiap kelompok dan nyatakan keterbatasannya.
C1: Spektrum energi dan fit hukum pangkat
Tugas.

1. Muat event, audit, dan buat histogram energi terdeposit (bin logaritmik) beserta jumlah
event per bin.
2. Bila ekspektasi latar dan luas efektif tersedia: bangun model µk (Φ0 , γ) = µastro
+ µatm
k
k , fit
dengan likelihood Poisson, dan laporkan γ̂ dan Φ̂0 dengan ketidakpastian.
3. Rencana cadangan bila model absolut tidak mungkin: fit bentuk spektrum energi terdeposit di atas Emin dengan hukum pangkat murni. Untuk kerapatan p(E) ∝ E −α pada
P
E ≥ Emin , penduga kemungkinan maksimum adalah α̂ = 1 + n/ i ln(Ei /Emin ) dengan
√
galat baku (α̂ − 1)/ n. Ini indeks spektrum event yang teramati, bukan indeks fluks.
4. Ukur kecocokan dengan deviance (Bab 8) dan bandingkan dengan simulasi Poisson dari
model terbaik.
5. Hitung ketidakpastian dengan profil likelihood dan bootstrap.
6. Uji kepekaan terhadap pilihan Emin (misalnya tiga nilai berbeda).
E = edep[edep >= E_min]
# energi terdeposit, satuan yang sama dengan E_min
n = len(E)
alpha_hat = 1.0 + n / np.sum(np.log(E / E_min))
alpha_err = (alpha_hat - 1.0) / np.sqrt(n)

Luaran khusus. Histogram energi dengan model terbaik dan pita ketidakpastian; grafik profil
likelihood; tabel kepekaan terhadap Emin .
Pertanyaan wajib.
 Mengapa spektrum energi terdeposit yang teramati berbeda dari spektrum fluks sejati?
Sebutkan minimal tiga efek (respons detektor, penyerapan Bumi, komponen latar).
 Mengapa latar atmosfer menjadi kurang penting pada energi tinggi?
 Bagaimana indeks hasil Anda dibandingkan dengan nilai publikasi dan dengan indeks sekitar 2 yang diharapkan dari akselerasi sederhana? Kutip sumber dan jangan menyimpulkan
lebih dari yang didukung data.

Jebakan umum. Menganggap indeks event sebagai indeks fluks; memakai χ2 Gaussian pada
bin hampir kosong; mengabaikan sensitivitas terhadap Emin .
C2: Topologi, komposisi flavor, dan isotropi
Tugas.
1. Hitung jumlah event track dan cascade (dan double bang bila ada). Hitung fraksi track
ftrack beserta interval kepercayaan binomial (Clopper-Pearson).
2. Bandingkan ftrack dengan ekspektasi untuk komposisi flavor 1 : 1 : 1. Ekspektasi ini
bergantung pada respons detektor; ambil dari rilis atau publikasi dan kutip. Lakukan uji
binomial.
3. Uji isotropi: seragamnya RA (uji Kolmogorov-Smirnov), distribusi lintang galaktik sin b
terhadap ekspektasi dari pengacakan RA (hasil Monte Carlo), dan peta langit terpisah
untuk track dan cascade.

4. Jelaskan mengapa galat sudut track dan cascade berbeda, dan dampaknya pada pembacaan peta.
from scipy.stats import binomtest
# k = jumlah track teramati, n = total, f_exp = fraksi track yang diharapkan (dari
rilis/publikasi)
uji = binomtest(k, n, f_exp, alternative="two-sided")
ci = uji.proportion_ci(confidence_level=0.68, method="exact")
# Clopper-Pearson

Luaran khusus. Diagram batang topologi; grafik sin b dengan pita ekspektasi; peta langit
track dan cascade.
Pertanyaan wajib.
 Mengapa rasio track terhadap cascade membawa informasi tentang komposisi flavor, dan
mengapa tidak dapat langsung diubah menjadi rasio flavor?
 Apa yang dapat dan tidak dapat disimpulkan dari isotropi pada statistik sekecil ini?
 Bagaimana hasil ini dikaitkan dengan klaim bahwa neutrino difus kebanyakan berasal dari
luar galaksi? (Jawab dengan hati-hati dan kutip sumber.)

Jebakan umum. Mengabaikan ketergantungan akseptansi pada deklinasi saat membandingkan
dengan sebaran isotropik analitik (gunakan pengacakan RA); menyimpulkan flavor dari satu
rasio tanpa ketidakpastian.


## 9.5 Jalur D: Alert dan Domain Waktu

D1: Katalog alert ICECAT-1 dan cross-match sumber
Data. ICECAT-1 (katalog alert track IceCube). Periksa README untuk kolom: posisi, galat
atau daerah kesalahan, energi, nilai signalness, waktu.
Tugas.
1. Muat dan audit katalog. Catat jumlah alert, rentang waktu, dan apakah daerah kesalahan
diberikan sebagai radius atau kontur.
2. Buat distribusi energi, signalness, dan luas daerah kesalahan; peta langit alert; distribusi
lintang galaktik.
3. Pra-registrasi. Pilih satu katalog sumber (misalnya blazar atau AGN dari katalog gamma,
yang dapat diperoleh dari HEASARC atau VizieR) dan satu aturan seleksi sebelum
menghitung. Catat versi dan epoch katalog.
4. Untuk tiap alert, hitung jumlah sumber katalog di dalam daerah kesalahan. Jumlahkan
menjadi Ncocok .
5. Hitung nilai harapan di bawah hipotesis kebetulan dengan mengacak RA alert (mempertahankan δ dan daerah kesalahan) paling sedikit 1000 kali. Laporkan p-value.
6. [L] Ulangi dengan pembobotan oleh signalness atau dengan membatasi pada sumber paling
terang, dan laporkan sebagai analisis tambahan dengan trial factor yang jujur.

Luaran khusus. Empat gambar distribusi; histogram Ncocok dari pengacakan dengan garis
nilai teramati.
Pertanyaan wajib.
 Mengapa daerah kesalahan yang luas membuat cross-match mudah “berhasil” secara kebetulan?
 Berapa banyak katalog dan seleksi yang Anda coba, dan bagaimana itu memengaruhi
interpretasi p-value?
 Apa arti signalness, dan mengapa ia bukan probabilitas bahwa sebuah alert berasal dari
sumber tertentu?

Jebakan umum. Membandingkan sistem koordinat atau epoch yang berbeda; mengabaikan
efek tepi daerah kesalahan; mencoba banyak katalog lalu hanya melaporkan yang berhasil.
D2: Analisis temporal TXS 0506+056
Data. Data titik sumber terkait TXS 0506+056 (rilis terkait publikasi Science 2018, mencakup
pengamatan 2008 sampai Oktober 2017). Periksa README: apakah rilis memuat seluruh langit
atau hanya sekitar sumber, dan apakah ada informasi livetime.
Tugas.
1. Pilih event dalam radius tertentu dari TXS 0506+056 (tetapkan radius dan alasannya
sebelum melihat hasil).
2. Gambar waktu event (MJD), jumlah kumulatif terhadap waktu, dan bandingkan dengan
ekspektasi laju konstan. Karena konfigurasi detektor dan livetime berubah antar musim,
normalisasi dengan livetime.
3. Tingkat minimum, berbasis hitungan: pindai jendela waktu [t0 , t0 + ∆t] pada rentang
lebar dan posisi yang ditetapkan sebelumnya. Untuk tiap jendela, hitung peluang Poisson
mendapat sekurang-kurangnya k event bila nilai harapan latar µb (diestimasi dari laju
latar dan livetime jendela). Catat jendela dengan p-value terkecil.
4. Koreksi trial factor atas pemindaian jendela: acak waktu event dalam tiap musim, ulangi
pemindaian, dan bandingkan p-value minimum teramati dengan distribusi p-value minimum dari pengacakan.
5. Bandingkan signifikansi time-integrated (dari analisis Jalur A bila tersedia atau dihitung
sendiri secara sederhana) dengan signifikansi time-dependent.
6. Bandingkan dengan temuan analisis arsip dalam publikasi Science 2018 (cari angkanya,
kutip, dan bedakan dari hasil Anda). [L] Ganti jendela kotak dengan jendela Gaussian
dan bandingkan.
Luaran khusus. Kurva kumulatif event terhadap waktu; grafik p-value jendela terhadap t0
dan ∆t; histogram p-value minimum dari pengacakan.
Pertanyaan wajib.
 Mengapa pemilihan jendela setelah melihat data merupakan bentuk trial?

 Mengapa analisis time-dependent dapat lebih sensitif untuk sumber yang berkilat, dan
mengapa pengacakan waktu harus dilakukan di dalam musim?
 Apa yang dapat dan tidak dapat dikatakan tentang hubungan neutrino dengan kilatan
gamma dari satu sumber saja?

Jebakan umum. Mengabaikan livetime yang berbeda antar musim; memilih jendela setelah
melihat hasil; memperlakukan p-value minimum sebagai p-value tunggal.


## 9.6 Jalur E: Fisika Partikel Inti

E1: Osilasi neutrino atmosfer
Data. Sampel osilasi 3 tahun berstatistik tinggi. Gerbang 0 menentukan apakah rilis
memuat event individual, histogram, atau juga ekspektasi tanpa osilasi dari simulasi.
Tugas.
1. Baca README dan tentukan variabel yang tersedia (energi terekonstruksi, sudut zenit,
topologi) serta apakah ada ekspektasi tanpa osilasi.
2. Bangun histogram dua dimensi event terhadap Ereco dan cos θz .
3. Hitung panjang lintasan L(θz ) (rumus Bab 5.5) dan L/Ereco . Gambarkan laju event terhadap L/E untuk event dari bawah dan cari penurunan (dip).
4. Bila ekspektasi tanpa osilasi tersedia: bangun model µij = µ0ij Psurv (E, L; ∆m2 , sin2 2θ).
Bila tidak: gunakan rasio event naik terhadap event turun pada | cos θz | yang sama, dengan
asumsi fluks atmosfer simetris atas-bawah pada energi tinggi (nyatakan batas validitas
asumsi ini).
5. Pindai grid (∆m2 , sin2 2θ) dengan likelihood atau deviance Poisson. Gambar kontur kepercayaan (untuk dua parameter bebas, ∆deviance = 2,30 untuk sekitar 68% dan 4,61 untuk
sekitar 90%).
6. Bandingkan ∆m2 terbaik dengan nilai acuan dari literatur (kutip sumbernya).
def panjang_lintasan(cos_zen, h=15.0, R=6371.0):
"""Panjang lintasan (km) dari titik produksi di atmosfer ke detektor."""
return np.sqrt(R**2 * cos_zen**2 + 2.0 * R * h + h**2) - R * cos_zen
def P_survival(E_GeV, L_km, dm2=2.5e-3, s2_2th=1.0):
return 1.0 - s2_2th * np.sin(1.267 * dm2 * L_km / E_GeV) ** 2

Luaran khusus. Peta 2D event; grafik laju terhadap L/E; kontur kepercayaan (∆m2 , sin2 2θ).
Pertanyaan wajib.
 Mengapa dip tampak pada L/E tertentu, dan mengapa ia tampak lebih lemah daripada
prediksi teoretis? (Petunjuk: resolusi energi dan sudut.)
 Mengapa asumsi simetri atas-bawah rusak pada energi rendah?
 Efek sistematik apa yang paling dapat menggeser ∆m2 terbaik Anda, dan bagaimana
Anda mengujinya?

Jebakan umum. Menyamakan Ereco dengan Eν sejati; mengabaikan ketinggian produksi pada
L; memakai cos θz dengan tanda terbalik; mengabaikan normalisasi fluks atmosfer sebagai parameter gangguan.
E2: Resonansi Glashow
Data. Rilis data untuk kandidat resonansi Glashow pertama. Isinya dapat berupa informasi
event, bukan sampel besar; baca README dan makalah pendampingnya.
Tugas.
2 /(2m ) dan lebar energi resonansi dari Γ . Hitung
1. Perhitungan. Hitung Eres = MW
e
W
σpuncak dengan pendekatan Breit-Wigner (Bab 5.6) dan bandingkan dengan nilai literatur
(kutip).

2. Hitung panjang interaksi pada puncak resonansi di es dan rata-rata di Bumi: λ = 1/(ne σ)
dengan ne = ρNA (Z/A). Gunakan ρ ≈ 0,92 g/cm3 dan Z/A ≈ 10/18 untuk es, serta
ρ ≈ 5,5 g/cm3 dan Z/A ≈ 0,5 untuk Bumi. Anda seharusnya memperoleh orde belasan
hingga puluhan kilometer (lebih pendek di Bumi daripada di es). Bandingkan dengan
diameter Bumi. Apa konsekuensinya bagi arah kedatangan peristiwa resonan?
3. Baca data kandidat: energi terdeposit, arah, topologi, waktu. Bandingkan energi terdeposit dengan jendela resonansi dan jelaskan mengapa Eν tidak sama dengan energi
terdeposit (energi yang dibawa neutrino, muon, atau hadron yang tidak terekam).
4. Dari makalah pendamping, ambil jumlah event yang diharapkan dan latar yang relevan
(kutip). Hitung peluang Poisson mengamati sekurang-kurangnya satu event pada kondisi
tersebut.
5. Bahas apa yang dapat disimpulkan dari satu event tentang mekanisme produksi (pp versus
pγ).
mW = 80.38e9
# eV
me = 0.511e6
# eV
E_res = mW**2 / (2.0 * me)
print(E_res / 1e15, "PeV")

# eV

GeV2_ke_cm2 = 3.894e-28
# 1 GeV^-2 dalam cm^2
sigma_puncak = 1.5 * 16.0 * np.pi / (80.38**2) * 0.107 * 1.0 * GeV2_ke_cm2
print(sigma_puncak, "cm^2")

# cm^2

Luaran khusus. Tabel perhitungan analitik lengkap dengan satuan; grafik sederhana λ(E) di
es dan Bumi jika Anda ingin; tabel perbandingan nilai Anda dengan literatur.
Pertanyaan wajib.
 Mengapa resonansi hanya terjadi pada antineutrino elektron dan bukan neutrino elektron?
(Petunjuk: bilangan lepton dan muatan.)
 Mengapa satu event tidak dapat menetapkan mekanisme produksi, dan apa yang dibutuhkan untuk menetapkannya?
 Seberapa yakin Anda bahwa event itu resonan dan bukan interaksi biasa berenergi tinggi?
Beri argumen kuantitatif dengan angka yang Anda kutip.

Jebakan umum. Kekeliruan konversi antara eV, GeV, dan PeV; memakai σ parsial sebagai
σ total; mencampur Eν dengan energi terdeposit; menarik kesimpulan statistik kuat dari satu
event.


# 10 Panduan Penulisan Laporan


## 10.1 Struktur dan anggaran halaman

Laporan akhir berisi 6 sampai 8 halaman (tidak termasuk lampiran), dalam bahasa Indonesia
baku.
Bagian

Halaman

Ringkasan

0,3

1. Pendahuluan

0,5

2. Data

1

3. Metode

1,5

4. Hasil

2

5. Validasi

1

6. Diskusi dan Keterbatasan

1

7. Kesimpulan

0,3

Referensi

–

Isi
Pertanyaan, data, metode, hasil utama dengan
angka dan ketidakpastiannya, keterbatasan utama
(maksimal 150 kata)
Konteks Nobel 2026 dan IceCube, pertanyaan
jalur Anda, mengapa pertanyaan itu penting
Sumber, versi, jumlah event, kolom yang dipakai,
hasil audit, batasan penggunaan
Seleksi, latar, likelihood atau model, uji statistik, ketidakpastian, pseudo-experiment, keputusan
analisis dan alasannya
Angka utama, gambar, tabel, tanpa interpretasi
berlebihan
Tabel validasi dan penjelasan selisih; jawaban pertanyaan wajib Bab 9.1
Interpretasi fisis, penjelasan alternatif, keterbatasan, pertanyaan wajib jalur
Apa yang ditemukan, dan apa yang tidak dapat
disimpulkan
Data, perangkat lunak, dan literatur

Lampiran (di luar batas halaman): ringkasan data-quality log, deklarasi alat bantu, dan
ringkasan log kerja.


## 10.2 Aturan angka, gambar, dan tabel

 Setiap gambar memiliki keterangan yang berdiri sendiri: apa yang digambar, data apa,
dan apa yang harus dilihat pembaca. Sumbu berlabel dengan satuan.
 Setiap angka harus dapat ditelusuri ke satu sel notebook atau berkas hasil
(results/tables). Penjamin mutu memeriksa ini sebelum pengumpulan.
 Angka dilaporkan dengan ketidakpastiannya dan jumlah angka penting yang sesuai. Jangan menulis n̂s = 23,41729 bila ketidakpastiannya ±8.
 Pisahkan dengan jelas hasil kami dari angka publikasi. Angka publikasi selalu dikutip.

 Tabel validasi memakai kolom: kuantitas, nilai kami, nilai acuan, sumber, selisih, penjelasan.
 Pada tiap hasil statistik tuliskan: satu sisi atau dua sisi, pra- atau pasca-trial, dan jumlah
pseudo-experiment.


## 10.3 Hierarki klaim

Bahasa laporan harus sesuai dengan kekuatan bukti.
Hindari

Gunakan

“Kami membuktikan bahwa NGC 1068
adalah sumber neutrino.”

“Analisis kami menunjukkan kelebihan event
di dekat NGC 1068 dengan signifikansi pratrial sebesar Xσ, konsisten dengan hasil publikasi sebelumnya.”
“Hasil kami lebih lemah daripada publikasi.
Kami menduga sebagian selisih berasal dari
binning respons detektor dan telah mengujinya dengan cara berikut.”
“Kami tidak menemukan bukti sinyal dengan
sensitivitas analisis ini; batas atas fluks pada
tingkat kepercayaan 90% adalah . . . .”
“Signifikansi pasca-trial adalah Y σ (satu sisi)
berdasarkan M pseudo-experiment.”

“Hasil kami salah karena data publik
jelek.”

“Tidak ada sinyal.”

“Hasilnya sangat signifikan.”


## 10.4 Sitasi

Cantumkan di daftar referensi: setiap dataset yang dipakai (ikuti sitasi yang disarankan pada
halaman rilis), setiap perangkat lunak yang penting (misalnya SkyLLH bila dipakai), dan setiap makalah yang angkanya Anda bandingkan. Gunakan satu gaya sitasi secara konsisten
(disarankan penomoran).


## 10.5 Keterbatasan dan deklarasi alat bantu

Bagian Keterbatasan adalah bagian yang dinilai, bukan formalitas. Tuliskan asumsi yang Anda
buat, penyederhanaan yang membedakan analisis Anda dari analisis kolaborasi, dan hal yang
tidak dapat Anda uji. Bila Anda memakai alat bantu (termasuk asisten AI atau paket perangkat
lunak siap pakai) sesuai izin dosen, nyatakan alatnya, untuk apa, dan bagaimana Anda memverifikasi keluarannya.


## 10.6 Kesalahan penulisan yang sering terjadi

1. Menulis hasil tanpa ketidakpastian atau tanpa menyebut jumlah pseudo-experiment.
2. Menjelaskan metode secara umum tetapi tidak menyebut nilai parameter yang dipakai
(radius, bin, seed).

3. Menyimpulkan lebih dari yang didukung data.
4. Mengganti angka di laporan setelah notebook dibekukan tanpa menjalankan ulang notebook.
5. Menyalin kalimat dari paper atau dari sumber lain tanpa menyatakannya.


# 11 Poster dan Mini-simposium


## 11.1 Poster

Ukuran A1 potret (594 × 841 mm), diserahkan dalam PDF. Gunakan perangkat apa pun yang
Anda kuasai. Rancang untuk dibaca dari jarak dua meter.
 Judul yang menyatakan pertanyaan atau temuan, nama kelompok dan jalur.
 Tiga pesan utama di bagian atas dalam kalimat sederhana.
 Alur baca kiri ke kanan, atas ke bawah: Pertanyaan, Data, Metode, Hasil (2 sampai 3
gambar utama), Validasi, Keterbatasan, Rujukan.
 Gambar besar dengan keterangan singkat. Satu gambar yang jelas lebih baik daripada
empat yang padat.
 Ukuran huruf minimal 24 pt untuk teks isi, 32 pt untuk subjudul.
 Cantumkan di sudut poster lokasi repositori dan versi notebook beku, agar pengunjung
dapat memeriksa.


## 11.2 Format simposium

Format ditetapkan dosen. Dua opsi:
Opsi A (satu sesi, sekitar 130 menit). Pembukaan 10 menit. Ronde poster 1 (45 menit):
enam kelompok berdiri di poster, kelompok lain berkeliling dan mengisi lembar komentar.
Ronde poster 2 (45 menit): peran ditukar dengan lima kelompok lainnya. Sesi “Komite
Nobel mini” 30 menit.
Opsi B (dua sesi). Presentasi lisan 7 menit ditambah tanya jawab 3 menit per kelompok (11
kelompok), dibagi dua sesi.


## 11.3 Penjelasan lisan tiga menit

Siapkan versi ringkas yang dapat disampaikan oleh anggota mana pun:
1. Pertanyaan kami (satu kalimat).
2. Data yang kami pakai dan batasannya.
3. Apa yang kami lakukan (metode utama, tanpa rincian kode).
4. Apa hasil kami, dengan angka dan ketidakpastiannya.

5. Apa yang berbeda dari hasil publikasi, dan mengapa.
6. Apa yang tidak dapat kami simpulkan.
Semua anggota harus siap menjawab pertanyaan tentang bagian mana pun. Penjawab dipilih
oleh penanya, bukan oleh kelompok.


## 11.4 Komite Nobel mini

Pada sesi ini, penguji (dosen dan perwakilan kelompok lain) mengajukan pertanyaan yang menguji pemahaman, bukan hafalan. Contoh pertanyaan yang dapat Anda duga:
1. Apa asumsi terpenting dalam analisis Anda, dan apa yang terjadi bila asumsi itu salah?
2. Bagaimana Anda tahu kode Anda benar? Uji apa yang Anda jalankan pada data tiruan?
3. Apa bedanya signifikansi pra-trial dan pasca-trial, dan mana yang Anda laporkan?
4. Mengapa Anda memilih radius, jumlah bin, atau seleksi itu? Apakah dipilih sebelum atau
sesudah melihat hasil?
5. Jika selisih dengan publikasi sebesar itu, apa penjelasan paling mungkin, dan bagaimana
Anda mengujinya?
6. Apa penjelasan alternatif yang konsisten dengan data Anda?
7. Pengamatan apa yang akan melemahkan kesimpulan Anda?
8. Mengapa Hadiah Nobel 2026 diberikan hanya kepada satu orang, padahal pekerjaannya
adalah kerja kolaboratif besar? (Jawab dengan sitasi dan pertimbangan.)
9. Apa yang akan Anda lakukan dengan satu minggu tambahan?
10. Bagian mana dari analisis ini yang paling Anda ragukan?


## 11.5 Lembar komentar sejawat saat simposium

Setiap pengunjung mengisi satu lembar per poster:
Kelompok yang dikunjungi
Satu hal yang jelas dan
meyakinkan
Satu hal yang kurang jelas
Satu pertanyaan yang tidak
terjawab
Penilaian kejelasan (1 sampai
5)

Replikasi antar Kelompok


## 12.1 Tujuan dan pemetaan

Dalam sains, hasil yang tidak dapat diulang tidak dapat dipercaya. Pada Minggu 4, setiap
kelompok mereplikasi analisis kelompok lain, dan analisisnya direplikasi kelompok lain. Replikasi
bukan penghakiman, tetapi cara bersama menemukan kekeliruan sebelum pengumpulan akhir.


## 12.2 Kelompok replikator

Kelompok yang direplikasi

A1
A2
A3
B1
B2
C1
C2
D1
D2
E1
E2

A2
A3
A1
B2
B1
C2
C1
D2
D1
E2
E1

Paket replikasi yang harus diserahkan

Kelompok yang direplikasi menyerahkan, pada akhir Minggu 3:
1. notebook beku v1 beserta berkas pendukung di src/;
2. requirements.txt dan instruksi menjalankan, termasuk versi Python;
3. lokasi data dan daftar checksum SHA-256;
4. daftar angka kunci (5 sampai 8 angka) beserta nilai yang dilaporkan dan toleransinya;
5. draf laporan.


## 12.3 Protokol lima tahap

1. Persiapan lingkungan. Buat lingkungan baru dari requirements.txt. Catat setiap
masalah instalasi.
2. Menjalankan dari awal. Mulai ulang kernel dan jalankan semua sel secara berurutan
tanpa mengubah kode. Catat setiap galat dan setiap langkah manual yang diperlukan.
3. Membandingkan angka kunci. Bandingkan hasil Anda dengan nilai yang dilaporkan.
4. Penghitungan ulang independen. Pilih satu angka kunci (disarankan yang paling
penting) dan hitung ulang dengan kode Anda sendiri dari data mentah, tanpa menyalin
kode mereka.
5. Telaah kritis. Baca draf laporan dan periksa: apakah klaim sesuai angka, apakah asumsi
dinyatakan, apakah pertanyaan wajib dijawab.


## 12.4 Toleransi pencocokan

 Besaran deterministik (jumlah event, ringkasan data, hasil fit dengan optimisasi deterministik) harus cocok sampai ketelitian numerik; selisih relatif lebih dari sekitar 10−6 perlu
dijelaskan.
 Hasil pseudo-experiment bergantung pada seed. Bila seed sama, hasil harus identik. Bila
p
seed berbeda, p-value harus konsisten dalam galat binomial σp ≈ p(1 − p)/M .
 Hasil analisis independen Anda (tahap 4) boleh berbeda bila ada pilihan analisis yang
berbeda; yang dinilai adalah apakah selisihnya dapat dijelaskan.


## 12.5 Laporan replikasi

Isi laporan replikasi 1 halaman (templat Lampiran E): hasil tiap tahap, tingkat replikasi, daftar
masalah (kritis, penting, minor), dan saran. Tingkat replikasi:
Penuh. Semua angka kunci cocok dalam toleransi dan notebook berjalan tanpa intervensi.
Sebagian. Notebook berjalan tetapi sebagian angka kunci tidak cocok, atau butuh intervensi
manual.
Tidak. Notebook tidak dapat dijalankan, atau hasil kunci tidak cocok dan penyebabnya tidak
ditemukan.


## 12.6 Etika replikasi

 Tulis dengan sopan dan spesifik. Hindari “kodenya salah”. Gunakan “kami tidak dapat
mereproduksi angka X (nilai kami Y, nilai laporan Z); kami menduga penyebabnya . . . ”.
 Kelompok yang direplikasi menanggapi tiap masalah: diperbaiki (dengan catatan perubahan) atau dijelaskan mengapa tidak diperbaiki.
 Tidak ada penalti bagi kelompok yang hasilnya tidak tereplikasi karena kesalahan yang
jujur dan dilaporkan; yang dinilai adalah kualitas penanganannya.

Penilaian


## 13.1 Komponen dan bobot

Komponen

Bobot

Pengolahan data

25

Metode statistik

25

Validasi dan ketidakpastian

20

Interpretasi fisika

15

Reproducibility

10

Kontribusi individu

5

Indikator utama
Audit lengkap, transformasi benar, keputusan pembersihan terdokumentasi, data-quality log
Likelihood dan test statistic tepat, latar diestimasi benar, pseudo-experiment, trial factor dipahami
Perbandingan dengan benchmark, interval kepercayaan, analisis kepekaan, penjelasan selisih, jawaban
pertanyaan wajib
Hubungan hasil dengan fisika partikel dan astrofisika,
penjelasan alternatif, keterbatasan diakui
Notebook berjalan dari awal sampai akhir (6 poin);
kualitas peran sebagai replikator dan tanggapan terhadap replikasi (4 poin)
Refleksi dan penilaian sejawat

Total 100 poin. Nilai komponen pertama sampai kelima adalah nilai kelompok. Komponen
keenam bersifat individu. Dosen dapat menyesuaikan bobot dan menetapkan konversi ke huruf
mutu.


## 13.2 Deskriptor kinerja

Pengolahan data.
Sangat baik. Audit mencakup satuan, definisi kolom, batas fisis, duplikat, nilai hilang, dan per
musim; setiap keputusan pembersihan dicatat dengan alasan; gambar awal menunjukkan
pemahaman data.
Baik. Audit lengkap tetapi beberapa keputusan tanpa alasan.
Cukup. Audit dasar; satuan atau definisi kolom diasumsikan tanpa verifikasi.
Kurang. Data langsung dipakai tanpa audit, atau ada kesalahan satuan yang tidak terdeteksi.
Metode statistik.
Sangat baik. Likelihood benar dan diuji pada data tiruan; latar dan pseudo-experiment tepat;
p-value dan sigma dilaporkan dengan konvensi jelas; trial factor ditangani benar.
Baik. Metode benar tetapi pengujian pada data tiruan atau penanganan trial kurang lengkap.
Cukup. Metode berjalan tetapi ada kesalahan konsep (misalnya mengasumsikan distribusi χ2
tanpa uji).
Kurang. Metode tidak dapat dijalankan atau menghasilkan angka tidak bermakna.
Validasi dan ketidakpastian.

Sangat baik. Tabel validasi lengkap; selisih dijelaskan dan diuji; ketidakpastian dan kepekaan
dilaporkan; pertanyaan wajib dijawab dengan bukti dari analisis sendiri.
Baik. Validasi dan ketidakpastian ada tetapi penjelasan selisih bersifat dugaan.
Cukup. Hanya sebagian yang divalidasi atau ketidakpastian tidak lengkap.
Kurang. Tidak ada validasi atau tidak ada ketidakpastian.
Interpretasi fisika.
Sangat baik. Kesimpulan sesuai bukti, penjelasan alternatif dibahas, hubungan dengan fisika
partikel dan astrofisika jelas dan tersitasi.
Baik. Interpretasi benar tetapi alternatif kurang dibahas.
Cukup. Interpretasi umum, kurang terkait hasil sendiri.
Kurang. Kesimpulan melampaui data atau tidak terkait hasil.
Reproducibility.
Sangat baik. Notebook berjalan penuh di mesin lain, versi dan seed tercatat, laporan replikasi
yang diberikan teliti, tanggapan terhadap masukan baik.
Baik. Notebook berjalan dengan sedikit intervensi; laporan replikasi cukup.
Cukup. Notebook membutuhkan banyak intervensi.
Kurang. Notebook tidak dapat dijalankan.


## 13.3 Penilaian sejawat dan refleksi

Setiap anggota mengisi penilaian sejawat (Lampiran C) untuk keempat rekannya, menilai kontribusi, keandalan, dan kerja sama, disertai alasan singkat. Refleksi individu (maksimal 1 halaman) menjawab: apa kontribusi saya, apa yang saya pelajari dari data dan statistik, apa yang
akan saya lakukan berbeda, dan satu hal yang saya ragukan dari hasil kelompok. Penilaian
sejawat dibaca dosen bersama log kerja; pola ketimpangan yang konsisten dapat memengaruhi
komponen kontribusi individu.


# 14 Pertanyaan yang Sering Muncul dan Pemecahan Masalah

Data tidak dapat diunduh atau formatnya berbeda dari yang Anda duga. Baca
README dan dokumen pendamping. Bila masih bermasalah, bawa ke dosen pada klinik
terdekat. Gunakan salinan data kelas.
TS selalu nol. Periksa satuan: galat sudut dalam derajat atau radian? Periksa apakah B
dalam per steradian (bukan per derajat kuadrat) dan apakah S memakai σ dalam radian.
Periksa radius pencarian dan definisi galat sudut di README.
TS selalu sangat besar atau distribusinya tidak masuk akal. Pastikan pengacakan RA
benar-benar dilakukan sebelum perhitungan. Periksa konsistensi satuan antara S dan B.
Uji pada data tiruan isotropik; sekitar separuh nilai TS seharusnya nol.

n̂s selalu menempel pada batas atas. Periksa batas optimisasi, radius yang terlalu kecil
atau besar, dan galat sudut yang terlalu kecil. Gambar fungsi ln L(ns ) untuk melihat
bentuknya.
Pseudo-experiment terlalu lambat. Hitung hanya event dalam radius (trik Bab 6.3), gunakan cKDTree untuk pencarian tetangga, vektorisasi, dan kurangi M saat pengembangan.
Jalankan M penuh hanya pada eksekusi akhir. Ukur waktu satu iterasi dan susun anggaran
waktu.
Hasil kami berbeda dari paper. Itu wajar dan merupakan bagian dari pelajaran. Catat
selisih di tabel validasi, lalu uji penjelasan: binning respons, versi data, definisi galat
sudut, model yang disederhanakan, jumlah pseudo-experiment. Jangan memaksa angka
cocok.
Hasil kami terlalu bagus (misalnya lebih dari 5σ). Curigai kesalahan sebelum merayakan: kebocoran informasi (memakai data tanpa pengacakan), kekeliruan satuan, praversus pasca-trial, pilihan setelah melihat data. Konsultasikan dengan dosen.
Notebook tidak jalan di mesin lain. Hindari jalur absolut; gunakan jalur relatif terhadap
akar proyek. Periksa requirements.txt, versi Python, lokasi data, dan seed. Uji di mesin
anggota lain sebelum pembekuan.
Memori tidak cukup. Pakai tipe data lebih kecil (float32) bila aman, proses per musim,
hindari menyalin data besar, dan simpan hasil antara ke berkas.
Transformasi koordinat dengan astropy lambat. Kirim array ke SkyCoord, bukan memanggilnya baris demi baris.
Bolehkah memakai SkyLLH? Untuk Jalur A, SkyLLH dapat dipakai sebagai pembanding
validasi dengan deklarasi. Ia tidak menggantikan tingkat minimum yang harus Anda tulis
dan pahami sendiri.
Bagaimana mengutip data? Gunakan “suggested citation” pada halaman rilis (contoh rilis
NGC 1068: IceCube Collaboration (2022), dataset, DOI 10.21234/03fq-rh11).
Seorang anggota tidak berkontribusi. Catat di log kerja, bicarakan dengan anggota itu
dan koordinator, lalu laporkan ke dosen sebelum Minggu 3. Jangan menunggu penilaian
sejawat.
Kelompok lain tampak lebih maju. Proyek ini bukan perlombaan kecepatan. Hasil yang
jujur dan dapat direplikasi lebih bernilai daripada hasil yang besar tetapi tidak teruji.


# Lampiran A: Lembar Rumus

Besaran

Rumus

Sudut Cherenkov
Foton
Cherenkov
(FrankTamm)
Panjang interaksi
Peluang lolos
Jumlah event harapan

cos θc = 1/(nβ)
d2 N/(dx dλ) = (2πα/λ2 ) sin2 θc
λint = 1/(σNA ) (g cm−2 )
e−X/λint
R
Nexp = T Aeff (E, δ) Φ(E) dE

Besaran

Rumus

Fluks hukum pangkat
Peluang survival dua flavor

Φ(E) = Φ0 (E/E0 )−γ
P = 1 − sin2 2θ sin2 (1,267 ∆m2 L/E) (∆m2 dalam eV2 ,
L dalam km, E dalam GeV)
√
L = R2 cos2 θz + 2Rh + h2 − R cos θz
2 /(2m )
Eres = MW
e
2 )B
σpuncak ≈ g (16π/MW
masuk Bkeluar , g = 3/2
cos ψ = sin δ1 sin δ2 + cos δ1 cos δ2 cos(α1 − α2 )
B(δ) = h(sin δ)/(2π)
S = exp(−ψ 2 /2σ 2 )/(2πσ 2 )
Q
L(ns ) = i [(ns /N )Si + (1 − ns /N )Bi ]
TS = 2 ln[L(n̂s )/L(0)]
p = (k + 1)/(M + 1)
Z = Φ−1 (1 − p)
p
σp = p(1 − p)/M
P
√
α̂ = 1 + n/ i ln(Ei /Emin ), galat (α̂ − 1)/ n

Panjang lintasan atmosfer
Energi resonansi Glashow
Puncak resonansi
Jarak sudut
Kerapatan latar
Sinyal Gaussian
Likelihood sumber titik
Test statistic
p-value pseudo-experiment
Sigma satu sisi
Galat binomial pada p
Penduga
indeks
hukum
pangkat
Deviance Poisson
Konversi cm2

B

P
D = 2 k [µk − nk + nk ln(nk /µk )]
1 GeV−2 = 3,894 × 10−28 cm2

Glosarium

Istilah

Arti

Neutrino

Lepton netral berinteraksi hanya lewat interaksi lemah dan gravitasi, tiga flavor.
Jenis neutrino menurut lepton bermuatan pasangannya: elektron, muon, tau.
Interaksi lemah lewat W ± atau Z 0 .

Flavor
Arus bermuatan, arus netral
Radiasi Cherenkov
Track, cascade,
bang
Luas efektif

double

Livetime
Right ascension
deklinasi
Scrambling
Pseudo-experiment

(RA),

Cahaya yang dipancarkan partikel bermuatan yang bergerak
lebih cepat daripada cahaya dalam medium.
Tiga topologi event IceCube: jejak panjang, gumpalan cahaya,
dan dua cascade berurutan.
Luas ekuivalen yang memberi laju event jika dikalikan fluks;
menggabungkan peluang interaksi, deteksi, dan seleksi.
Waktu detektor benar-benar mengambil data yang valid; tidak
sama dengan waktu kalender.
Koordinat ekuatorial langit, setara bujur dan lintang.
Mengacak RA event untuk membangun data tanpa sinyal dengan
mempertahankan sifat instrumen.
Realisasi data simulasi (misalnya data teracak) dipakai untuk
memperoleh distribusi statistik di bawah suatu hipotesis.

Istilah

Arti

Test statistic (TS)

Besaran yang meringkas seberapa baik data cocok dengan sinyal
dibandingkan tanpa sinyal.
Peluang memperoleh statistik sekurang-kurangnya sebesar teramati bila hanya ada latar.
Signifikansi sebelum dan sesudah memperhitungkan banyaknya
lokasi atau sumber yang diperiksa.
Faktor koreksi akibat banyaknya pemeriksaan (look-elsewhere effect).
Fluks terkecil yang dapat dibatasi atau ditemukan dengan kriteria standar (Bab 6.7).
Perkiraan peluang sebuah alert berasal dari sumber astrofisika,
bukan dari latar atmosfer.
High-Energy Starting Events: event berenergi tinggi yang
bermula di dalam detektor.
Matriks pencampuran neutrino yang menghubungkan keadaan
flavor dan keadaan massa.
Produksi W − secara resonan dari ν̄e + e− pada sekitar 6,3 PeV.
Hasil acuan (dari publikasi atau skrip rilis) untuk memvalidasi
analisis.
Dapat dijalankan ulang oleh orang lain dan menghasilkan hasil
yang sama.
Catatan hasil audit data dan keputusan pembersihan.

p-value
Pra-trial, pasca-trial
Trial factor
Sensitivitas, discovery potential
Signalness
HESE
PMNS
Resonansi Glashow
Benchmark
Reproducible
Data-quality log


# Lampiran C: Templat Log Kerja dan Penilaian Sejawat

Log kerja (satu baris per sesi kerja)
Tanggal

Anggota

Apa yang dikerjakan

48

Keputusan atau masalah

Penilaian sejawat (satu formulir untuk tiap rekan)
Aspek

Nilai
(1
sampai 5)

Alasan singkat

Kontribusi pada analisis atau
penulisan
Keandalan (tepat waktu, menepati
janji)
Kerja sama dan komunikasi
Kualitas pekerjaan (benar, teliti)


# Lampiran D: Templat Data-quality Log

Butir

Temuan

Keputusan dan alasan

Sumber data (URL
atau DOI)
Tanggal unduh dan
versi
Checksum (SHA-256)
Jumlah berkas dan
jumlah baris
Nama
dan
satuan kolom (sesuai
README)
Definisi galat sudut
Rentang nilai tiap
kolom
Nilai hilang
Duplikat
Outlier atau nilai
tidak fisis
Ringkasan per musim
atau periode
Batasan penggunaan
data
Event yang dibuang
(jumlah dan alasan)


# Lampiran E: Formulir Laporan Replikasi

Kelompok replikator
Kelompok yang direplikasi
Tanggal replikasi

Tahap 1 sampai 3.
- [ ] Lingkungan berhasil dibuat dari requirements.txt. Masalah: . . .
- [ ] Notebook berjalan dari awal sampai akhir tanpa intervensi. Masalah: . . .
- [ ] Checksum data cocok.
Perbandingan angka kunci.

Angka kunci

Nilai laporan

Nilai replikasi

Toleransi

Cocok?

Tahap 4 (penghitungan ulang independen). Angka yang dihitung ulang: . . . Hasil: . . .
Tahap 5 (telaah kritis).
- [ ] Klaim di laporan sesuai dengan angka.
- [ ] Asumsi dan keterbatasan dinyatakan.
- [ ] Pertanyaan wajib jalur dan Bab 9.1 dijawab.
Tingkat replikasi (pilih satu): - [ ] penuh

- [ ] sebagian

- [ ] tidak.

Masalah kritis: . . .
Masalah penting: . . .
Masalah minor: . . .
Saran: . . .


# Lampiran F: Kerangka Laporan dalam LaTeX

Anda boleh menulis laporan dengan alat apa pun. Bila memakai LATEX, kerangka berikut dapat
dipakai.
\documentclass[11pt,a4paper]{article}
\usepackage[a4paper,margin=2.5cm]{geometry}
\usepackage[indonesian]{babel}
\usepackage{amsmath,amssymb,graphicx,booktabs}
\usepackage[hidelinks]{hyperref}
\title{Judul Laporan: Pertanyaan atau Temuan Kelompok}
\author{Kelompok X (Jalur Y): nama anggota}
\date{}
\begin{document}
\maketitle

\begin{abstract}
Maksimal 150 kata: pertanyaan, data, metode, hasil utama
dengan ketidakpastian, keterbatasan utama.
\end{abstract}
\section{Pendahuluan}
\section{Data}
\section{Metode}
\section{Hasil}
\section{Validasi}
\section{Diskusi dan Keterbatasan}
\section{Kesimpulan}
\begin{thebibliography}{9}
\bibitem{data} Sitasi dataset sesuai halaman rilis.
\end{thebibliography}
\end{document}


# Lampiran G: Daftar Periksa

Pembekuan notebook (akhir Minggu 3)
- [ ] Kernel dimulai ulang dan semua sel dijalankan berurutan tanpa galat.
- [ ] Tidak ada jalur absolut; semua jalur relatif terhadap akar proyek.
- [ ] Seed acak ditetapkan dan dicatat; versi paket dicetak di sel pertama.
- [ ] Checksum data tercatat; data mentah tidak diubah.
- [ ] Semua gambar dan angka dihasilkan oleh kode dan disimpan di results.
- [ ] Berkas ringkasan angka (misalnya hasil utama.json) tersedia.
- [ ] README menjelaskan cara menjalankan dan memperkirakan waktu eksekusi.
- [ ] Versi diberi label (misalnya v1.0) dan dicatat tanggalnya.

Pengumpulan akhir (H+1 setelah simposium)
- [ ] Laporan 6 sampai 8 halaman dengan semua bagian pada Bab 10.
- [ ] Setiap angka dapat ditelusuri ke notebook; penjamin mutu sudah memeriksa.
- [ ] Tabel validasi dan jawaban pertanyaan wajib (Bab 9.1 dan jalur) ada.
- [ ] Bagian Keterbatasan dan deklarasi alat bantu ada.
- [ ] Semua sitasi data, perangkat lunak, dan literatur ada.
- [ ] Notebook akhir dibekukan ulang dengan label versi baru; perubahan dari v1 tercatat.
- [ ] Tanggapan terhadap laporan replikasi terdokumentasi.
- [ ] Log kerja, refleksi individu, dan penilaian sejawat dikumpulkan.


# Lampiran H: Referensi

1. Nobel Prize in Physics 2026, NobelPrize.org, dan siaran pers Akademi Ilmu Pengetahuan
Kerajaan Swedia, 6 Oktober 2026. https://www.nobelprize.org/prizes/physics/
2026/
2. IceCube Collaboration, IceCube Data for Neutrino Point-Source Searches Years 20082018, arXiv:2101.09836 (2021). Dataset: All-sky point-source IceCube data: years 20082018. https://icecube.wisc.edu/science/data/PS-IC40-IC86_VII
3. IceCube Collaboration, Time-integrated Neutrino Source Searches with 10 years of IceCube
Data, Phys. Rev. Lett. 124, 051103 (2020).
4. IceCube Collaboration, IceCube Second Track Data Release IceTracks-DR2: Data from
2008-2022 for Neutrino Source Searches, arXiv:2605.19040.
5. IceCube Collaboration, Evidence for neutrino emission from the nearby active galaxy NGC
1068, Science (2022), arXiv:2211.09972. Dataset DOI: 10.21234/03fq-rh11.
6. IceCube Collaboration, Neutrino emission from the direction of the blazar TXS 0506+056
prior to the IceCube-170922A alert, Science 361, 147 (2018), arXiv:1807.08794.
7. IceCube Collaboration, HESE 7,5 tahun, Phys.
Rev.
D 104, 022002 (2021),
arXiv:2011.03545. Rilis data HESE 12 tahun dan ICECAT-1 pada portal data IceCube.
8. IceCube Collaboration, Detection of a particle shower at the Glashow resonance with IceCube, Nature 591, 220 (2021), arXiv:2110.15051, DOI 10.1038/s41586-021-03256-1.
9. IceCube Collaboration, IceCat-1: The IceCube Event Catalog of Alert Tracks, Astrophys.
J. Suppl. 269, 25 (2023), arXiv:2304.01174.

10. C. Bellenghi dkk., Extending SkyLLH software for neutrino point source analyses with 10
years of IceCube public data, arXiv:2308.12733.
11. R. Gandhi, C. Quigg, M. H. Reno, I. Sarcevic, Ultrahigh-energy neutrino interactions,
Astropart. Phys. 5, 81 (1996), arXiv:hep-ph/9512364, DOI 10.1016/0927-6505(96)000084.
12. Particle Data Group, Review of Particle Physics (untuk massa W , lebar W , parameter
osilasi, dan penampang lintang acuan).
Catatan: periksa detail bibliografi (volume, halaman, tahun) terhadap sumber aslinya sebelum
menyitasi di laporan Anda.