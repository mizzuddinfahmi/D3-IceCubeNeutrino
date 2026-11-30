# Protokol *Blind Analysis* — Kelompok D (Jalur D)

**Penanggung jawab:** Muhammad Salman Salim Barabud (Analis Fisika / QA)
**Berlaku sejak:** pra-registrasi 18 November 2026 · **revisi QA:** 26 November 2026

Tujuan protokol: setiap keputusan yang bisa menggeser signifikansi diambil **sebelum** kami melihat hasil pada data riil. Dengan begitu angka akhir tidak bisa "disetel" tanpa sengaja (*p-hacking*).

---

## 1. Apa yang "buta" dan apa yang boleh dilihat

| Boleh dilihat sebelum unblinding | Tidak boleh dilihat sebelum unblinding |
|---|---|
| Hash SHA-256, jumlah baris, rentang nilai (G0/G1) | Waktu event dalam radius seleksi TXS 0506+056 |
| Distribusi $\sin\delta$ seluruh langit, livetime per musim | Hasil pemindaian $(t_0, \Delta t)$ pada data riil |
| Semua hasil pada data **ter-scramble** atau **sintetis** | $k_\text{obs}$, $p_\text{lokal}$, $p_\text{post}$ riil |
| Peta langit ICECAT-1 (D1) | Plot kurva kumulatif event di sekitar TXS **dengan sumbu waktu** |

Catatan: Gambar 3 (sebaran spasial event 5° di sekitar TXS) boleh dibuat **tanpa informasi waktu**. Kurva kumulatif terhadap MJD (Minggu 2 Azzam) dibuat dulu pada data ter-scramble. Versi riilnya baru dibuat setelah unblinding.

## 2. Parameter yang dikunci (pra-registrasi + amandemen QA)

| Parameter | Nilai | Status |
|---|---|---|
| Sumber | TXS 0506+056, RA 77.3582°, Dec +5.69314° (J2000) | dikunci 18/11 |
| Radius seleksi | 5.0° (seleksi & Gambar 3) | dikunci 18/11 |
| Rentang $t_0$ | MJD 54561–58018 (IC40 mulai 5 Apr 2008) | **amandemen QA A1** |
| Rentang $\Delta t$ | 10–300 hari, dengan syarat $t_0+\Delta t \le 58018$ | **amandemen QA A1** |
| Skema null | *in-season time scrambling*, 6 musim | dikunci 18/11 |
| Jumlah pseudo-eksperimen $M$ | ☐ 1000 (hasil batas bawah bila $k=0$) / ☐ 10 000 | **tim memutuskan (A2)** |
| Analisis utama tambahan | ☐ Poisson radius 1° / ☐ likelihood berbobot spasial / ☐ tidak ada | **tim memutuskan (A3)** |
| Seed | `numpy.random.default_rng(42)` | dikunci 18/11 |

Kotak ☐ diisi dalam rapat dan dicatat di `log_kerja.md` (tanggal, yang hadir), **sebelum** langkah 3 di bawah.

## 3. Urutan unblinding

1. **Gerbang G2 lulus** pada data sintetis: *null test* ($\hat n_s \approx 0$, distribusi $p$ lokal mendekati uniform) dan *signal injection* (sinyal yang disuntikkan terekonstruksi pada $t_0$, $\Delta t$ yang benar).
2. **Code review QA lulus** untuk 6 syarat di `qa_review_minggu2.md` §B1.
3. **Bekukan kode**: commit + tag `pre-unblind`. Hash commit dicatat di sini: `__________`.
4. **Jalankan sekali** pada data riil. Simpan `hasil_utama.json` apa adanya.
5. **Tidak ada perubahan metode setelah langkah 4.** Kalau ada bug yang ditemukan setelah unblinding, perbaiki, jalankan ulang, dan laporkan **kedua** hasil beserta alasannya di Bab 6.

## 4. Aturan pelaporan

- Semua angka di laporan dan poster berasal dari `hasil_utama.json` lewat `results/tables/angka_kunci.tex` (dibuat otomatis oleh notebook 06). Tidak ada angka yang diketik tangan.
- Hasil negatif atau di bawah 3σ tetap dilaporkan dengan cara yang sama.
- Bahasa klaim mengikuti hierarki proporsional: *"ekses dengan signifikansi pasca-trial X σ"*. Tidak memakai kata "membuktikan" untuk hasil < 5σ.

## 5. Tanda tangan

| Nama | Peran | Setuju protokol (tanggal) |
|---|---|---|
| Muhammad Izzuddin Fahmi | Koordinator | |
| Muhammad Azzam Rahmadani | Analis Data | |
| Mochammad Adriansyah Al Rizki | Analis Statistik | |
| Muhammad Salman Salim Barabud | Analis Fisika / QA | |
