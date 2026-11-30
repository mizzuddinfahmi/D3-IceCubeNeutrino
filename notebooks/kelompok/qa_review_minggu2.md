# Laporan QA Minggu 2 — Code Review & Audit Angka

**Penelaah:** Muhammad Salman Salim Barabud (Analis Fisika / QA)
**Tanggal:** 26 November 2026
**Cakupan:** `src/utils.py`, `notebooks/03`–`05`, `logs/rencana_analisis.md`, `MASTERPLAN.md`
**Status data saat review:** `data/`, `results/`, `report/` masih kosong di Drive, jadi review ini statis (membaca kode), belum menjalankan pipeline pada data riil. Kondisi ini justru baik untuk *blind analysis*: semua temuan di bawah bisa diperbaiki **sebelum** data riil dibuka.

Skala keparahan: **[BLOKIR]** harus diperbaiki sebelum unblinding · **[PENTING]** memengaruhi angka/klaim · **[MINOR]** kerapian/risiko kecil.

---

## A. Temuan pada desain analisis (pra-registrasi)

### A1. [BLOKIR] Jendela waktu bisa "menelan" IC170922A
Pra-registrasi: $t_0 \in$ MJD 54500–58000 dan $\Delta t \in [10, 300]$ hari, dengan jendela $[t_0, t_0+\Delta t]$. Maka ujung jendela bisa mencapai MJD 58300, padahal IC170922A terjadi pada **MJD 58018** (22 September 2017). Pertanyaan D2 meminta ekses **sebelum dan independen dari** alert; kalau jendela boleh mencakup alert, pemindaian bisa "menemukan" alert itu sendiri.
**Perbaikan:** tambahkan syarat $t_0 + \Delta t \le 58018$ (atau keluarkan event IC170922A secara eksplisit dan catat di pra-registrasi). Catatan kecil: IC40 baru mulai 5 April 2008 (≈ MJD 54561), jadi $t_0 < 54561$ hanya menambah jendela kosong.

### A2. [BLOKIR] $M = 1000$ pseudo-eksperimen tidak bisa menghasilkan 3.5σ
Dengan konvensi $p = (k+1)/(M+1)$ di `compute_pvalue`, nilai $p$ terkecil yang mungkin adalah $1/1001 \approx 10^{-3}$, setara **≈ 3.09σ**. Publikasi melaporkan post-trial $2\times10^{-4}$ (3.5σ). Jadi dengan $M=1000$, kelompok **tidak mungkin** mereproduksi 3.5σ; paling jauh menyatakan batas bawah "> 3.1σ".
Contoh "3.41σ" di daftar periksa integritas MASTERPLAN juga tidak bisa dicapai dengan $M = 1000$. Angka itu harus dihapus, karena aturan ketertelusuran melarang angka yang tidak berasal dari `hasil_utama.json`.
**Perbaikan (pilih satu, catat sebelum unblinding):** (i) naikkan $M$ ke ≥ 10⁴ (resolusi sampai ≈ 3.7σ), atau (ii) pertahankan $M = 1000$ dan laporkan hasil sebagai batas bawah bila $k = 0$. Pembaruan dari 1000 ke 10000 sudah disebut di komentar notebook 04 ("besarkan ke 10000 untuk final") tetapi tidak di pra-registrasi, jadi samakan.

### A3. [PENTING] Radius 5° + hitungan Poisson polos → flare 2014–2015 hampir tak terlihat
Publikasi: ekses 13 ± 5 event di atas latar **5.8 event dalam bin 1°** selama jendela 158 hari, dengan likelihood yang memakai bobot spasial **dan** energi. Analisis kelompok (MASTERPLAN, Adriansyah) menghitung jumlah event dalam radius 5° tanpa bobot spasial atau energi.
Luas kerucut 5° kira-kira 25× luas kerucut 1° ($[1-\cos 5°]/[1-\cos 1°] \approx 25$), sehingga latar menjadi ≈ 145 event, sementara sinyal tetap ≈ 13. Perkiraan kasar: $13/\sqrt{145} \approx 1\sigma$. Notebook 07 sel 7.2 menghitung ini secara eksplisit.
Lebih buruk lagi: simulasi latar murni di notebook 07 sel 7.5 menunjukkan bahwa pemindaian grid pra-registrasi pada radius 5° **rutin** menghasilkan $p_\text{min}$ lokal jauh lebih kecil daripada $p$ lokal flare 2014–2015 yang sebenarnya (sel 7.6). Artinya, pada radius 5° pemindaian kemungkinan besar akan menunjuk fluktuasi latar, bukan flare.
Jadi hasil "tidak signifikan" pada 5° **bukan** bukti bahwa flare tidak ada. Hasil itu adalah konsekuensi pilihan metode.
**Rekomendasi (keputusan tim, harus dicatat sebelum unblinding):** pertahankan 5° untuk seleksi data dan Gambar 3, tetapi tambahkan sebagai analisis utama salah satu dari: (a) hitungan Poisson dalam radius ≈ 1°, atau (b) likelihood tak-terbinning berbobot spasial dalam jendela waktu (fungsi `signal_pdf` dan `log_likelihood` sudah tersedia di `utils.py`). Variasi radius 4/5/6° di Minggu 4 sebaiknya diperluas ke 1/2/5°.

### A4. [PENTING] Benchmark G3 di MASTERPLAN keliru
- Tertulis "pra-trial **4.1σ**". Angka 4.1σ di makalah adalah hasil **time-integrated 9.5 tahun yang mencakup IC170922A** (p = 0.002 %, dinilai *a posteriori*). Itu bukan hasil time-dependent.
- Angka time-dependent yang benar (Science 361, 147–151, 2018; arXiv:1807.08794):
  - Jendela **kotak**: p pra-trial 7×10⁻⁵ → setelah koreksi 6 periode data 2×10⁻⁴ (**3.5σ**).
  - Jendela **Gaussian**: p pra-trial 3×10⁻⁵ → 10⁻⁴ (3.7σ).
  - Hasil akhir: ambil yang lebih signifikan (Gaussian) × faktor 2 untuk pilihan bentuk jendela → 2×10⁻⁴ (**3.5σ**).
- Karena kelompok memakai jendela **kotak**, pembanding yang adil adalah baris jendela kotak (MJD 56937.81–57096.21, 158 hari). Semua nilai ini sudah dikunci di `notebooks/06_validasi.ipynb`.

### A5. [PENTING] `Fig_S4/S5_tabulated.txt` bukan sumber angka validasi
Di makalah, Fig. S4 adalah distribusi *energy proxy* muon untuk berbagai energi neutrino sejati, dan Fig. S5 adalah distribusi energi neutrino sejati untuk proxy tertentu (prior $E^{-2.1}$). Keduanya adalah **respons energi detektor**; keduanya **tidak berisi** $T_0$, $\Delta T$, $\hat n_s$, atau signifikansi. Angka G3 diambil dari teks makalah (sudah di notebook 06). Fig. S4/S5 tetap berguna untuk pertanyaan Umum-Q1 (informasi energi yang hilang).

### A6. [PENTING] Skema scrambling berbeda dari IceCube — harus disebut di Bab 5
IceCube mengestimasi signifikansi dengan **mengacak RA** data periode 2012–2015. Kelompok memakai **in-season time scrambling**. Kedua cara sah, tetapi distribusi nolnya berbeda, sehingga selisih signifikansi sebagian berasal dari sini. Penjelasan ini masuk ke kolom "penjelasan selisih" Tabel G3.

### A7. [MINOR] Struktur trial berbeda
IceCube memindai **tiap periode data terpisah** lalu mengoreksi dengan faktor $T_\text{total}/T_\text{periode}$ (≈ 3.2 untuk IC86b). Kelompok memindai **satu grid kontinu** 2008–2017 lalu mengoreksi dengan Monte Carlo. Koreksi kelompok lebih "jujur" untuk grid-nya sendiri, tetapi angkanya tidak bisa dibandingkan 1:1 dengan faktor 3.2 × 2.

### A8. [MINOR] Jumlah alert ICECAT-1
MASTERPLAN dan pra-registrasi menyebut **348** alert, sedangkan makalah ICECAT-1 (ApJS 269, 25, 2023) melaporkan **275** event. Kalau berkas di `data/raw/` berisi 348 baris, berarti versinya lebih baru. Tulis versi Dataverse dan tanggal unduh di `data_quality_log.md`, dan pakai angka dari berkas (bukan dari makalah) di laporan.
Koordinat IC170922A di pra-registrasi (77.43°, +5.79°) cocok dengan nilai ICECAT-1; nilai di makalah alert 2017 sedikit berbeda karena rekonstruksinya diperbarui.

---

## B. Temuan pada kode

### B1. [BLOKIR] Fungsi inti Jalur D belum ada
`utils.py` belum punya: (i) pemindaian jendela waktu Poisson, (ii) *in-season time scrambling*, (iii) tabel musim/livetime. Notebook 03–05 masih templat umum Jalur A/B (contoh sumber NGC 1068). Bagian *look-ahead bias* belum bisa direview karena kode pemindaiannya belum ditulis.
**Syarat QA untuk kode pemindaian (akan saya cek saat PR masuk):**
1. Laju latar $R_\text{bkg}$ dihitung dari data **di luar** jendela yang diuji (atau dari data yang di-scramble), bukan dari seluruh data termasuk jendela itu.
2. Grid $(t_0, \Delta t)$ ditetapkan dari konstanta pra-registrasi, **bukan** dari waktu event (misalnya `t0 = times[i]`), karena jendela yang menempel pada event mengubah statistik.
3. $\Delta t_\text{eff}$ = livetime di dalam jendela, bukan selisih kalender, karena ada celah *uptime* antar musim.
4. Scrambling waktu dilakukan **per musim** (IC40, IC59, IC79, IC86a, IC86b, IC86c): waktu diacak di dalam musim yang sama, posisi dan energi event tidak berubah.
5. `rng = np.random.default_rng(42)` dibuat sekali; tidak ada `np.random.*` global.
6. $p$ Poisson memakai `scipy.stats.poisson.sf(k-1, mu_b)` (stabil untuk $p$ kecil), bukan `1 - cdf`.

### B2. [PENTING] `angular_distance` di notebook 04 ≠ `utils.angular_distance_deg`
Versi di `utils.py` mengembalikan **derajat**; salinan di notebook 04 mengembalikan **radian**. Notebook 03–05 menyalin fungsi alih-alih `from src.utils import ...`. Kalau suatu saat dicampur, `signal_pdf` (butuh radian) akan menerima derajat, sehingga $S$ salah dengan faktor $(180/\pi)^2$ tanpa ada galat yang muncul.
**Perbaikan:** hapus salinan di notebook; impor dari `src/utils.py` saja.

### B3. [PENTING] `log_likelihood` bisa menghasilkan `-inf`
Kalau suatu event jatuh di bin $\sin\delta$ yang kosong, nilai $B = 0$; jika $S \approx 0$ juga, maka $\log 0 = -\infty$ dan optimasi gagal tanpa pesan. Tambahkan batas bawah, misalnya `B = np.maximum(B, 1e-12)`, dan pakai `np.interp` pada pusat bin seperti di notebook 04.

### B4. [MINOR] `signal_pdf` memakai pendekatan langit datar
Gaussian 2D $\propto e^{-\psi^2/2\sigma^2}$ hanya tepat untuk $\sigma \lesssim$ beberapa derajat. Untuk event PS 9.5 tahun ini aman. Untuk alert ICECAT-1, galat sudutnya asimetris (kontur 90 %, beberapa sampai > 10°), jadi jangan pakai `signal_pdf` untuk alert. Pakai kontur dari katalog.

### B5. [MINOR] `scramble_ra` uniform
Asumsi RA uniform sah karena rotasi Bumi, ditambah lokasi IceCube di Kutub Selatan membuat penerimaan detektor hampir tidak bergantung RA bila dirata-rata ≥ 1 hari. Untuk analisis Jalur D yang dipakai adalah scrambling **waktu** (B1 poin 4), bukan RA.

### B6. [MINOR] Isi lain
- Notebook 04: `N_PSEUDO = 1000` dengan komentar "10000 untuk final". Satukan dengan keputusan A2.
- Notebook 04: contoh sumber NGC 1068 harus diganti TXS 0506+056 (RA 77.3582°, Dec +5.69314°).
- `hasil_utama.json` harus memakai kunci yang dibaca notebook 06 (lihat bagian C).

---

## C. Skema `results/tables/hasil_utama.json` yang dibutuhkan QA

Notebook 06 membaca kunci berikut. Mohon Adriansyah menulis tepat nama-nama ini:

| Kunci | Arti | Satuan |
|---|---|---|
| `t0_obs` | awal jendela terbaik | MJD |
| `dt_obs` | durasi jendela terbaik | hari |
| `k_obs` | jumlah event teramati dalam jendela | — |
| `mu_b` | ekspektasi latar dalam jendela | event |
| `ns_hat` | estimasi event sinyal ($k - \mu_b$ atau hasil fit) | event |
| `p_lokal` | $p$ pra-trial | — |
| `p_post` | $p$ pasca-trial (Monte Carlo) | — |
| `n_pseudo` | jumlah pseudo-eksperimen $M$ | — |
| `radius_deg` | radius seleksi | derajat |
| `seed` | seed RNG | — |

Signifikansi (σ) **tidak** perlu disimpan: notebook 06 menghitungnya dari `p_lokal` dan `p_post` dengan `norm.isf`, sehingga tidak ada dua sumber angka yang bisa berbeda.

---

## D. Koreksi isi jawaban di Matriks Pertanyaan Wajib (MASTERPLAN)

- **D2-Q3:** "deteksi neutrino **membuktikan** keberadaan proton ultra-relativistik" berlebihan untuk satu sumber dengan bukti 3.5σ. Klaim yang proporsional: *mendukung* adanya percepatan hadron. Selain itu, fakta kunci belum masuk: selama flare 2014–2015 **tidak ada flare sinar-gamma**; luminositas gamma ≈ rata-rata jangka panjang dan lebih kecil dari luminositas neutrino.
- **Umum-Q1:** angka "~10 %" tidak bersumber. Hapus atau ganti dengan hasil uji kepekaan kelompok sendiri.
- **D1-Q3:** sudah benar arahnya. Tambahkan bahwa signalness bergantung pada spektrum astrofisika yang diasumsikan, dan dihitung dari jumlah ekspektasi event **di atas** energi $E$ pada deklinasi $\delta$.

Versi jawaban lengkap ada di `notebooks/07_interpretasi_fisika.ipynb`.

---

## E. Ringkasan tindakan

| # | Tindakan | PIC | Sebelum unblinding? |
|---|---|---|:---:|
| A1 | Batasi $t_0+\Delta t \le 58018$ | Adriansyah + Salman (catat di pra-reg) | Ya |
| A2 | Putuskan $M$ (10⁴ atau batas bawah) | Tim | Ya |
| A3 | Tambah analisis utama radius 1° / berbobot spasial | Tim | Ya |
| A4–A6 | Benchmark G3 & penjelasan selisih | Salman | — (sudah di notebook 06) |
| A8 | Catat versi ICECAT-1 | Azzam | — |
| B1 | Tulis fungsi scan + in-season scramble sesuai 6 syarat | Adriansyah | Ya |
| B2–B3 | Impor dari `utils`, batas bawah `B` | Adriansyah/Fahmi | Ya |
| C | Samakan kunci `hasil_utama.json` | Adriansyah | — |

**Referensi:** IceCube Collaboration, *Science* 361, 147–151 (2018), arXiv:1807.08794 · IceCube Collaboration, *ApJS* 269, 25 (2023), arXiv:2304.01174 · Abdollahi et al., *ApJS* 260, 53 (2022) (4FGL-DR3).
