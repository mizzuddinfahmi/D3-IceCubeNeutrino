# 🔍 Log Audit Keselarasan `notebooks/kelompok/` terhadap Rencana Resmi (`doc/`)

**Tanggal Audit:** 29 November 2026  
**Cakupan Audit:** `notebooks/kelompok/` (`06_validasi.ipynb`, `07_interpretasi_fisika.ipynb`, `protokol_blind_analysis.md`, `qa_review_minggu2.md`, `naskah_pitch_3menit.md`) vs. rencana resmi di `doc/MASTERPLAN.md`, `doc/ROADMAP_JALUR_D.md`, dan `logs/rencana_analisis.md`.

---

## 1. Ringkasan Eksekutif (Status: ⚠️ TIDAK SEJALAN / *SCOPE MISMATCH*)

Hasil telaah menunjukkan bahwa berkas-berkas di dalam `notebooks/kelompok/` **belum sejalan dengan rencana resmi terbaru di `doc/`**.  
- Rencana resmi di `doc/` (`MASTERPLAN.md`, `ROADMAP_JALUR_D.md`, dan `logs/rencana_analisis.md` pasca-commit `8a104e4`) mengunci proyek Kelompok D3 pada **Sub-Jalur D1** (**Katalog Alert ICECAT-1 & *Cross-Match* Sumber Astrofisika Fermi-LAT 4FGL-DR4 dengan *RA Scrambling***).
- Sebaliknya, seluruh berkas di `notebooks/kelompok/` disusun untuk **Sub-Jalur D2** (**Analisis *Flare* TXS 0506+056 2014–2015 Berbasis Jendela Waktu / *Time-Dependent Point-Source Search***).

---

## 2. Rincian Ketidaksesuaian per Komponen

| Aspek | Rencana Resmi (`doc/` & `logs/rencana_analisis.md`) | Isi `notebooks/kelompok/` | Status |
|---|---|---|---|
| **Sub-Jalur Fokus** | **D1:** Katalog Alert ICECAT-1 (348 alert) $\times$ Fermi-LAT 4FGL-DR4 | **D2:** *Time-dependent flare search* pada sumber tunggal TXS 0506+056 (2008–2017) | ❌ Tidak sejalan |
| **Metode Uji Null ($H_0$)** | *RA Scrambling* seragam ($\alpha \sim \text{Uniform}[0^\circ, 360^\circ)$), $M \ge 1.000$ | *In-season time scrambling* per 6 musim (IC40–IC86c) dalam jendela kotak $[t_0, t_0+\Delta t]$ | ❌ Tidak sejalan |
| **Benchmark Validasi (`06_validasi.ipynb`)** | Validasi terhadap **ICECAT-1 (Abbasi et al., *ApJS* 2023)** & `tabel_validasi.tex` | Benchmark terhadap **TXS 0506+056 *Science* 2018** (jendela MJD 56937.81–57096.21, 3.5$\sigma$) | ❌ Tidak sejalan |
| **Skema JSON yang Dibaca** | `results/tables/hasil_d1_crossmatch.json` (`N_cocok_obs`, $p$-value, `S_weighted`) | `results/tables/hasil_utama.json` (`t0_obs`, `dt_obs`, `k_obs`, `mu_b`, `ns_hat`, `p_lokal`, `p_post`) | ❌ Tidak sejalan |
| **Path Relatif Notebook** | Notebook berada di `notebooks/` (1 tingkat di bawah root) | Berada di `notebooks/kelompok/` (2 tingkat di bawah root); `Path('../results/tables')` mengarah ke `notebooks/results/tables` | ⚠️ Perlu perbaikan |
| **Naskah Pitch (`naskah_pitch_3menit.md`)** | Narasi *cross-match* ICECAT-1 $\times$ blazar Fermi 4FGL | Narasi pencarian *flare* TXS 0506+056 sebelum alert 2017 (2014–2015) | ❌ Tidak sejalan |
| **Kebersihan Direktori** | Bebas file sistem OS | Terdapat berkas `DS_Store` | ⚠️ Perlu dihapus |

---

## 3. Elemen yang Dapat Dipertahankan / Diadaptasi ke Jalur D1

Meskipun cakupan jalurnya berbeda, beberapa bagian dari `notebooks/kelompok/` tetap bernilai tinggi dan dapat diadaptasi:
1. **Kerangka Pertanyaan Wajib (`07_interpretasi_fisika.ipynb`):** Bagian mekanisme produksi fotohadronik ($p\gamma \to \Delta^+ \to n\pi^+ / p\pi^0$), pembahasan **D1-Q1** (radius galat besar $\rightarrow$ peluang *false match* tinggi), **D1-Q3** (*signalness* bergantung spektrum asumsi), serta **Umum-Q1** tetap relevan dengan Jalur D1.
2. **Standar QA & Integritas (`protokol_blind_analysis.md`, `qa_review_minggu2.md` §D):** Aturan ketertelusuran angka otomatis dari JSON $\to$ `results/tables/*.tex`, larangan *p-hacking* sebelum *unblinding*, serta koreksi bahasa klaim (*"mendukung bukti"* alih-alih *"membuktikan"* untuk $<5\sigma$) sesuai dengan semangat Gerbang G1–G3.

---

## 4. Rekomendasi Tindak Lanjut

1. **Sinkronisasi Arah Tim (Koordinator & QA):** Pastikan seluruh anggota sepakat penuh menjalankan **Sub-Jalur D1** sesuai `doc/MASTERPLAN.md` dan `logs/rencana_analisis.md`.
2. **Pemindahan & Refactor `06_validasi.ipynb` dan `07_interpretasi_fisika.ipynb`:**
   - Pindahkan ke `notebooks/06_validasi.ipynb` dan `notebooks/07_interpretasi_fisika.ipynb` (sejajar dengan `notebooks/00`–`05` agar `Path('../results/tables')` valid).
   - Ganti input `hasil_utama.json` dan benchmark TXS 2018 pada `06_validasi.ipynb` menjadi `hasil_d1_crossmatch.json`, analisis pembobotan *signalness* + *flux-cuts*, serta benchmark **ICECAT-1 (*ApJS* 2023)**.
3. **Pembaruan Dokumen Pendukung:**
   - Perbarui `protokol_blind_analysis.md` dan `naskah_pitch_3menit.md` agar mengunci parameter **D1** (katalog Fermi 4FGL-DR4, aturan $\psi_{ij} \le r_{90}$, dan *RA scrambling*).
   - Hapus `notebooks/kelompok/DS_Store`.
