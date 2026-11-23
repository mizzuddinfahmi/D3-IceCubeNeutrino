# Data-Quality Log
**Kelompok:** D3 | **Jalur:** D (Alert & Domain Waktu: TXS 0506+056) | **Versi:** 1.0  
**Tanggal Audit:** 2026-11-21  

---

## 1. Berkas Data Mentah & Checksum SHA-256 (Gate G0)

Semua berkas data mentah tersimpan dalam status *read-only* di direktori `data/raw/txs_0506/`.

| Nama Berkas | Deskripsi | Baris | Ukuran | SHA-256 (Ringkas) |
|---|---|:---:|:---:|---|
| `events_IC40.txt` | Event neutrino musim IC40 (2008–2009) | 31 | 1.1 KB | `54c8adf6974bee90...` |
| `events_IC59.txt` | Event neutrino musim IC59 (2009–2010) | 109 | 3.8 KB | `af4a0a38978ecbf9...` |
| `events_IC79.txt` | Event neutrino musim IC79 (2010–2011) | 97 | 3.4 KB | `a773804998336a24...` |
| `events_IC86a.txt` | Event neutrino musim IC86a (2011–2012) | 109 | 3.8 KB | `ac14b229e1e4f168...` |
| `events_IC86b.txt` | Event neutrino musim IC86b (2012–2015) | 320 | 11.2 KB | `876e5183ec805bcb...` |
| `events_IC86c.txt` | Event neutrino musim IC86c (2015–2017) | 591 | 20.7 KB | `b25e71973f64e338...` |
| `list_of_samples.txt` | Informasi rentang tanggal & densitas event per $\text{deg}^2$ | 7 | 356 B | `8bec9eae383033d3...` |
| `Fig_S4_tabulated.txt` | Kurva kumulatif benchmark paper Science 2018 | 91 | 7.0 KB | `4b62e5c0f785355a...` |
| `Fig_S5_tabulated.txt` | Kurva flare fit benchmark paper Science 2018 | 91 | 7.0 KB | `c943787b5cb37ef0...` |
| `IceCube_Gold_Bronze_Tracks.csv` | Katalog alert ICECAT-1 (kandidat multi-messenger) | 348 | 63.4 KB | `7d5013db3f210004...` |

*Catatan:* Berkas hash lengkap tersedia di [`logs/checksum_data_mentah.txt`](logs/checksum_data_mentah.txt).

---

## 2. Definisi & Satuan Kolom (Dataset TXS 0506+056)
- **`MJD`**: *Modified Julian Date* (hari desimal waktu kedatangan event). Rentang data: MJD 54567.35 s.d. 58057.26 (April 2008 – Oktober 2017, total ~9.5 tahun).
- **`Ra_deg`**: Right Ascension / Asensio Rekta (derajat, J2000). Rentang di sekitar TXS 0506+056 ($[70^\circ, 85^\circ]$).
- **`Dec_deg`**: Deklinasi (derajat, J2000). Rentang di sekitar TXS 0506+056 ($[0^\circ, 10^\circ]$).
- **`Unc_deg`**: Estimasi galat sudut rekonstruksi arah track (derajat, radius penampung penaksiran 1-sigma).
- **`log10(Ereco)`**: Logaritma berbasis 10 dari energi muon/track terekonstruksi dalam satuan GeV.

---

## 3. Hasil Pemeriksaan Integritas Gerbang G0

- [x] **Keterbacaan Berkas:** Seluruh 6 berkas musim `events_IC*.txt`, tabel sampel, dan tabel benchmark dapat dimuat dengan sempurna tanpa galat format.
- [x] **Ketersediaan Variabel Kunci:** Variabel waktu (`MJD`), koordinat arah (`Ra_deg`, `Dec_deg`), galat sudut (`Unc_deg`), dan energi (`log10(Ereco)`) lengkap 100% pada semua musim.
- [x] **Pemahaman README & Kolom:** Definisi satuan (derajat, MJD, $\log_{10}(\text{GeV})$) telah dicocokkan dan diverifikasi sesuai dokumen resmi pendamping rilis Science 2018.
- [x] **Batasan Penggunaan Data:** Data rilis TXS 0506+056 ini difilter dalam jendela spasial di sekitar sumber untuk pencarian variabilitas temporal dan flare titik, bukan untuk analisis fluks difus seluruh langit.
- [x] **Kesimpulan Gerbang G0:** **LOLOS DENGAN SEMPURNA (PASSED) $\to$ Siap masuk ke Gerbang G1 & Langkah Pembersihan.**

---

## 4. Riwayat Pembaruan
| Versi | Tanggal | Catatan |
|---|---|---|
| v1.0 | 2026-11-21 | Inisialisasi audit integritas Gerbang G0 & pencatatan hash SHA-256 untuk seluruh berkas data mentah Jalur D. |
