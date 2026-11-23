# 🤝 Panduan Kolaborasi Git Tim Kelompok D3
### Standar Operasional Prosedur (SOP) Pencegahan Konflik & Tumpang Tindih Kode

Dokumen ini adalah **pedoman wajib** bagi seluruh anggota tim (Fahmi, Azzam, Adrian, Salman) untuk memastikan pengerjaan proyek Final Project Fisika Partikel berjalan paralel tanpa terjadi bentrokan kode (*merge conflict*), kehilangan pekerjaan (*data loss*), atau penumpukan kode yang saling menimpa.

---

## 🛑 Hukum Utama Kolaborasi Git

> **"Konflik Git HANYA terjadi jika dua orang mengedit file yang sama pada baris yang sama secara bersamaan."**  
> Jika setiap anggota bekerja di **cabang (*branch*) terpisah** dan mengedit **file kepemilikannya masing-masing**, maka probabilitas konflik adalah **0%**.

---

## 🛡️ 1. Aturan Emas 1: Pantangan Commit Langsung ke `main`

1. Cabang `main` di repositori adalah **cabang produksi yang suci dan stabil**.
2. **DILARANG KERAS** melakukan `git push origin main` secara langsung saat sedang mengerjakan fitur/tugas harian.
3. Seluruh pekerjaan baru wajib dibuat di cabang fitur (*feature branch*) masing-masing.
4. Hanya Koordinator Tim (**Muhammad Izzuddin Fahmi**) yang berhak melakukan penggabungan (*merge*) ke `main` setelah meninjau *Pull Request* (PR).

### Konvensi Penamaan Branch:
Format: `<tipe>/<nama-panggilan>-<tugas>`
- Azzam: `feat/azzam-nb01-audit` atau `feat/azzam-nb02-skyplot`
- Adrian: `feat/adrian-nb04-poisson` atau `feat/adrian-nb05-scrambling`
- Salman: `feat/salman-d1-crossmatch` atau `feat/salman-nb06-validasi`
- Fahmi: `docs/fahmi-bab1-laporan` atau `ci/fahmi-repo-sync`

---

## 📂 2. Aturan Emas 2: Matriks Kepemilikan File (*File Ownership*)

Setiap anggota memiliki "wilayah kekuasaan" file yang telah dibagi tegas. Jangan pernah mengubah file milik rekan lain tanpa koordinasi.

| Anggota Tim | Wilayah File Utama yang Boleh Diedit | Dilarang Mengedit Tanpa Izin |
|:---|:---|:---|
| **Muhammad Azzam Rahmadani** | • `notebooks/01_*.ipynb`<br>• `notebooks/02_*.ipynb`<br>• `notebooks/03_*.ipynb`<br>• `notebooks/D1_01_*.ipynb`<br>• `logs/data_quality_log.md` | Notebook 04 s.d. 07, Notebook D1_02, D1_03 |
| **Mochammad Adriansyah Al Rizki** | • `notebooks/04_*.ipynb`<br>• `notebooks/05_*.ipynb`<br>• `notebooks/D1_03_*.ipynb`<br>• `results/tables/hasil_utama.json`<br>• `results/tables/hasil_d1_crossmatch.json` | Notebook 01 s.d. 03, Notebook 06, 07 |
| **Muhammad Salman Salim Barabud** | • `notebooks/D1_02_*.ipynb`<br>• `notebooks/06_*.ipynb`<br>• `notebooks/07_*.ipynb`<br>• `results/tables/tabel_validasi.tex`<br>• `results/tables/ringkasan_fisis.json` | Notebook 01 s.d. 05, Notebook D1_01 |
| **Muhammad Izzuddin Fahmi** | • `doc/report/*.tex`<br>• Kerangka umum repositori<br>• Manajemen *Pull Request* (PR) di GitHub | Seluruh sel algoritma notebook (hanya membaca/mereview) |

---

## 🐍 3. Aturan Emas 3: Menjinakkan Jupyter Notebook (`.ipynb`)

Jupyter Notebook adalah file teks berbasis **JSON**. Setiap kali Anda menjalankan sel, notebook merekam:
- Urutan eksekusi (`execution_count`: misalnya `[1]`, `[14]`)
- *Metadata* lingkungan lokal komputer Anda
- *Output cell* (termasuk gambar base64 yang sangat panjang)

Jika dua orang mengeksekusi notebook yang sama, Git akan menganggap seluruh JSON berubah total dan memicu *conflict nightmare*.

### Solusi Wajib Sebelum `git commit` Notebook:
1. Sebelum menyimpan dan melakukan *commit*, selalu lakukan:  
   **Jupyter Menu -> Kernel -> Restart Kernel and Clear All Outputs**.
2. **Jangan simpan gambar grafik di dalam notebook.** Simpan selalu grafik menggunakan `plt.savefig('results/figures/nama_file.pdf')` dan `plt.savefig('results/figures/nama_file.png')`.
3. Dengan cara ini, file notebook di Git hanya berisi kode bersih (*clean source code*), sehingga *diff* di Git sangat kecil dan tidak akan pernah konflik.

---

## 📝 4. Aturan Emas 4: Modularisasi Dokumen Laporan LaTeX

Jika 4 orang menulis di dalam **satu file tunggal `laporan.tex`**, maka saat *merge* pasti akan terjadi tabrakan baris teks!

### Solusinya: Pisahkan Dokumen Menjadi Beberapa Bab (*Sub-files*)
Struktur folder di [`doc/report/`](report/):
```text
doc/report/
├── laporan.tex           <-- Hanya berisi template utama & \input{} (Milik Fahmi)
├── sections/
│   ├── bab1_pendahuluan.tex  <-- Diedit oleh Fahmi
│   ├── bab2_data.tex         <-- Diedit oleh Azzam
│   ├── bab3_metodologi.tex   <-- Diedit oleh Adrian & Azzam
│   ├── bab4_hasil.tex        <-- Diedit oleh Adrian & Salman
│   └── bab5_diskusi.tex      <-- Diedit oleh Salman & Fahmi
└── referensi.bib         <-- Bersama (tambahkan sitasi di baris paling bawah)
```
Di dalam `laporan.tex`, cukup panggil:
```latex
\input{sections/bab1_pendahuluan}
\input{sections/bab2_data}
\input{sections/bab3_metodologi}
\input{sections/bab4_hasil}
\input{sections/bab5_diskusi}
```
Dengan modularisasi ini, Azzam menulis Bab 2 dan Salman menulis Bab 4 tanpa pernah saling menyentuh file yang sama!

---

## 🚀 5. Alur Kerja Harian Anggota Tim (SOP 6 Langkah)

Setiap kali anggota tim (misal Azzam) hendak mulai bekerja di laptopnya:

### Langkah 1: Selalu Awali dari Cabang `main` yang Paling Segar
```bash
git checkout main
git pull origin main
```
*Tujuan: Memastikan laptop Anda memiliki update terbaru dari rekan lain yang sudah disetujui.*

### Langkah 2: Buat Cabang Baru untuk Tugas Hari Itu
```bash
git checkout -b feat/azzam-nb01-audit
```

### Langkah 3: Kerjakan Tugas Hanya di File Kepemilikan Anda
- Edit notebook atau skrip Anda.
- Jalankan analisis.
- Sebelum commit notebook, bersihkan output (*Clear All Outputs*).

### Langkah 4: Simpan Perubahan (*Commit*) dengan Pesan yang Jelas
```bash
git add notebooks/01_akuisisi_audit_data.ipynb
git commit -m "feat(nb01): lengkapi verifikasi rentang MJD dan pemotongan energi 6 musim"
```
*(Hindari `git add .` secara membabi buta. Selalu `git add <nama_file_spesifik>`)*

### Langkah 5: Unggah (*Push*) Cabang Fitur Anda ke GitHub
```bash
git push -u origin feat/azzam-nb01-audit
```

### Langkah 6: Buka Pull Request (PR) di GitHub Web
1. Masuk ke halaman repo: [https://github.com/mizzuddinfahmi/D3-IceCubeNeutrino](https://github.com/mizzuddinfahmi/D3-IceCubeNeutrino)
2. Klik tombol hijau **"Compare & pull request"**.
3. Tulis deskripsi singkat apa yang telah selesai.
4. Beri tahu Koordinator (Fahmi) di grup WhatsApp: *"Bro Fahmi, PR fitur NB01 sudah naik, tolong di-review dan merge ke main ya."*
5. Fahmi membuka PR, klik **"Merge pull request"** -> **"Confirm merge"**.

---

## ⚠️ 6. Apa yang Harus Dilakukan Jika File Bersama (`src/utils.py`) Harus Berubah?

File `src/utils.py` adalah milik bersama (*shared library*).
1. **Aturan Komunikasi:** Sebelum menambahkan fungsi pembantu baru ke `src/utils.py`, infokan di grup obrolan tim.
2. **Aturan Penambahan:** Jangan mengubah fungsi yang sudah ada milik rekan lain. Cukup tambahkan fungsi baru Anda di bagian paling bawah file dengan komentar jelas:
   ```python
   # =========================================================================
   # Modul Fungsi Pembantu: Analisis Statistik Poisson (Author: Adrian)
   # =========================================================================
   def hitung_poisson_pvalue(...):
       ...
   ```

---

## 💡 7. Ringkasan Cheat Sheet Perintah Penting

| Situasi | Perintah Terminal |
|:---|:---|
| Mau mulai kerja hari baru | `git checkout main && git pull origin main` |
| Mau buat tugas baru | `git checkout -b feat/<nama>-<tugas>` |
| Mau cek file apa saja yang diubah | `git status` |
| Mau simpan perubahan aman | `git add <file> && git commit -m "pesan"` |
| Mau kirim ke GitHub | `git push -u origin <nama-branch>` |
| Mau pindah kembali ke main | `git checkout main` |
| Ada branch lokal yang sudah di-merge | `git branch -d <nama-branch>` |

