# 📓 Panduan Teknis & Arsitektur Pipeline Notebook Jalur D (D1 + D2)
### Proyek Akhir Fisika Partikel: Analisis Data Neutrino IceCube (Nobel Fisika 2026)
**Kelompok:** D3 | **Sub-Jalur:** D1 (ICECAT-1 Alert) & D2 (TXS 0506+056 Temporal Flare)  
**Lingkungan Eksekusi:** Kernel `icecube-uas` (Python 3.10+ / 3.12, Astropy, Scipy, Pandas, Matplotlib)

---

## 🗺️ Peta Ketergantungan Eksekusi Antar-Notebook

```mermaid
flowchart TD
    classDef d1 fill:#e1f5fe,stroke:#0288d1,stroke-width:2px;
    classDef d2 fill:#e8f5e9,stroke:#388e3c,stroke-width:2px;
    classDef data fill:#fffde7,stroke:#fbc02d,stroke-width:1.5px;
    classDef out fill:#f3e5f5,stroke:#7b1fa2,stroke-width:1.5px;

    %% Fondasi
    NB00["00_test_environment.ipynb\n(Verifikasi Dependensi & Kernel)"]:::d2 --> NB01
    RawTXS[("Data Mentah TXS 6 Musim\nevents_IC*.txt")]:::data --> NB01["01_akuisisi_audit_data.ipynb\n(Audit Fisis, Checksum, G0/G1)"]:::d2
    RawIce[("Data Mentah ICECAT-1\nIceCube_Gold_Bronze_Tracks.csv")]:::data --> NBD1_01["D1_01_icecat_audit.ipynb\n(Audit 348 Alert & 4 Plot)"]:::d1

    %% Cabang D2 (TXS)
    NB01 --> CleanTXS[("data/processed/events_clean.parquet\nseason_summary.csv")]:::data
    CleanTXS --> NB02["02_transformasi_visualisasi.ipynb\n(Koordinat Galaktik, 3 Plot M1)"]:::d2
    CleanTXS --> NB03["03_estimasi_latar.ipynb\n(Laju Livetime Musim & Kurva Kumulatif)"]:::d2
    LivetimeDoc[("list_of_samples.txt")]:::data --> NB03

    NB03 --> BkgRates[("data/processed/bkg_rates.json")]:::data
    CleanTXS --> NB04["04_inferensi_statistik.ipynb\n(2D Window Scan, Poisson & Time-Int)"]:::d2
    BkgRates --> NB04

    NB04 --> BestWin[("data/processed/flare_best_window.json\ntime_integrated_vs_dependent.json")]:::data
    BestWin --> NB05["05_ketidakpastian.ipynb\n(In-Season Scrambling M>=1000 & Trial)"]:::d2
    CleanTXS --> NB05
    BkgRates --> NB05

    NB05 --> HasilUtama[("results/tables/hasil_utama.json")]:::data
    HasilUtama --> NB06["06_validasi.ipynb\n(Komparasi vs Science 2018 Fig S4/S5)"]:::d2
    RefScience[("Fig_S4_tabulated.txt\nFig_S5_tabulated.txt")]:::data --> NB06

    %% Cabang D1 (ICECAT-1)
    NBD1_01 --> CleanIce[("data/processed/icecat_clean.parquet")]:::data
    CleanIce --> NBD1_02["D1_02_crossmatch.ipynb\n(Pencocokan vs Fermi 4FGL)"]:::d1
    RegDoc[("logs/rencana_analisis.md")]:::data --> NBD1_02
    CatFermi[("Katalog Fermi-LAT 4FGL-DR4")]:::data --> NBD1_02

    NBD1_02 --> MatchesObs[("data/processed/matches_observed.json")]:::data
    CleanIce --> NBD1_03["D1_03_ra_scrambling.ipynb\n(RA Scrambling M>=1000 & p-value)"]:::d1
    MatchesObs --> NBD1_03

    %% Sintesis Akhir
    NBD1_03 --> HasilD1[("results/tables/hasil_d1_crossmatch.json")]:::data
    HasilUtama --> NB07["07_interpretasi_fisika.ipynb\n(Sintesis Fotohadronik, Multi-Messenger & QA)"]:::d2
    HasilD1 --> NB07
    NB06 --> NB07

    NB07 --> Laporan["Naskah Laporan Akhir (report/laporan.pdf)\n& Poster Ilmiah A1"]:::out
```

---

## 📚 Daftar Berkas Notebook & Rincian Arsitektur

---

### PIPELINE SUB-JALUR D2: VARIABILITAS TEMPORAL BLAZAR TXS 0506+056

#### 1. `notebooks/00_test_environment.ipynb`
* **Peran:** Gerbang pengujian stabilitas lingkungan (*pre-flight sanity check*) sebelum menyentuh data.
* **Alur Eksekusi:**
  1. Pemeriksaan versi Python ($\ge 3.10$).
  2. Impor pustaka numerik dan sains (`numpy`, `scipy`, `pandas`, `astropy`, `matplotlib`).
  3. Uji coba modul internal `src/utils.py`.
  4. Unit test formula astrometri $\psi$ (*angular separation*) dan probabilitas kumulatif Poisson.
  5. Pembangkitan plot pengujian untuk memastikan backend grafik `matplotlib` berjalan mulus.
* **Pseudocode:**
  ```python
  # 1. Audit modul & dependensi
  import sys, numpy as np, pandas as pd, astropy, scipy, matplotlib
  assert sys.version_info >= (3, 10), "Versi Python tidak memenuhi syarat!"

  # 2. Uji fungsi astrometri & Poisson dari src/utils.py
  from src.utils import angsep, poiss_sf
  psi_test = angsep(ra1=0.0, dec1=0.0, ra2=0.0, dec2=90.0)
  assert np.isclose(psi_test, 90.0), "Formula angsep tidak akurat!"

  # 3. Uji visualisasi kanvas
  import matplotlib.pyplot as plt
  fig, ax = plt.subplots(figsize=(4, 3))
  ax.plot([0, 1], [0, 1], label="Test Line")
  ax.legend()
  fig.savefig("../results/figures/test_env.png")
  plt.close()
  ```
* **Input:** Konfigurasi environment sistem kernel `icecube-uas`.
* **Output:** Berkas verifikasi `results/figures/test_env.png`.
* **Kait Laporan:** Prasyarat reproduksibilitas ilmiah (Bab 1 & Lampiran A).

---

#### 2. `notebooks/01_akuisisi_audit_data.ipynb`
* **Peran:** Pemenuhan Gerbang Mutu G0 dan G1 (audit integritas berkas data mentah 6 musim).
* **Alur Eksekusi:**
  1. Membaca berkas checksum `logs/checksum_data_mentah.txt` dan memverifikasi integritas 6 berkas musim (`events_IC40.txt` s.d. `events_IC86c.txt`).
  2. Memuat seluruh berkas musim ke dalam Pandas DataFrame dengan nama kolom standar: `[MJD, Ra_deg, Dec_deg, Unc_deg, log10_Ereco]`.
  3. Melakukan audit batas fisis:
     - $\alpha \in [0^\circ, 360^\circ]$
     - $\delta \in [-90^\circ, +90^\circ]$
     - $\sigma > 0^\circ$ (galat sudut positif)
     - $\text{MJD} \in [54567, 58057]$
  4. Pengecekan nilai hilang (*missing values* / `NaN`) dan duplikasi event.
  5. Menghitung ringkasan statistik per musim (jumlah event, rentang waktu, median galat sudut).
  6. Menyimpan dataset bersih dalam format terkompresi Parquet.
* **Pseudocode:**
  ```python
  import glob, hashlib, pandas as pd, numpy as np

  # 1. Verifikasi Checksum SHA-256
  # Bandingkan hash aktual tiap berkas dengan checksum_data_mentah.txt

  # 2. Pemuatan 6 musim
  musim_files = sorted(glob.glob("../data/raw/txs_0506/**/events_IC*.txt", recursive=True))
  dfs = []
  kolom = ["MJD", "Ra_deg", "Dec_deg", "Unc_deg", "log10_Ereco"]

  for f in musim_files:
      df_musim = pd.read_csv(f, sep=r"\s+", comment="#", header=None, names=kolom)
      df_musim["musim"] = f.split("events_")[-1].replace(".txt", "")
      dfs.append(df_musim)

  df_all = pd.concat(dfs, ignore_index=True)

  # 3. Audit Batas Fisis & Konsistensi (G1 Assertions)
  assert len(df_all) == 1257, f"Total event tidak cocok: {len(df_all)} != 1257"
  assert df_all["Ra_deg"].between(0.0, 360.0).all()
  assert df_all["Dec_deg"].between(-90.0, 90.0).all()
  assert (df_all["Unc_deg"] > 0).all()
  assert df_all.isna().sum().sum() == 0, "Ditemukan nilai NaN!"

  # 4. Simpan Parquet & CSV Rangkuman
  df_all.to_parquet("../data/processed/events_clean.parquet", index=False)
  ringkasan = df_all.groupby("musim").agg(
      n_event=("MJD", "count"),
      mjd_min=("MJD", "min"),
      mjd_max=("MJD", "max"),
      unc_median=("Unc_deg", "median")
  )
  ringkasan.to_csv("../data/processed/season_summary.csv")
  ```
* **Input:**
  - `data/raw/txs_0506/.../events_IC*.txt` (6 berkas).
  - `logs/checksum_data_mentah.txt`.
* **Output:**
  - `data/processed/events_clean.parquet` (dataset gabungan bersih).
  - `data/processed/season_summary.csv` (ringkasan statistik musim).
  - Pembaruan `logs/data_quality_log.md`.
* **Kait Laporan:** Bab 2 (Data: Tabel statistik sampel 6 musim).

---

#### 3. `notebooks/02_transformasi_visualisasi.ipynb`
* **Peran:** Transformasi astrometri koordinat dan pembuatan 3 Gambar Utama Tonggak M1.
* **Alur Eksekusi:**
  1. Memuat dataset bersih `events_clean.parquet`.
  2. Konversi koordinat ekuator $(\alpha, \delta)$ ke galaktik $(l, b)$ menggunakan `astropy.coordinates.SkyCoord`.
  3. Menghitung jarak sudut pemisahan setiap event ke TXS 0506+056: $(\alpha_0, \delta_0) = (77{,}358^\circ, +5{,}693^\circ)$.
  4. Menyaring event di sekitar target ($r \le 5{,}0^\circ$).
  5. Membangun **3 Gambar Tonggak M1**:
     - **Fig 1:** Histogram distribusi energi rekonstruksi $\log_{10}(E_{\text{reco}}/\text{GeV})$.
     - **Fig 2:** Peta sebaran spasial bola langit (proyeksi Mollweide atau bidang tangensial sekitar TXS).
     - **Fig 3:** Diagram sebaran waktu kedatangan (MJD) vs energi rekonstruksi.
* **Pseudocode:**
  ```python
  from astropy.coordinates import SkyCoord
  import astropy.units as u
  import matplotlib.pyplot as plt

  df = pd.read_parquet("../data/processed/events_clean.parquet")

  # 1. Transformasi Astrometri
  coords = SkyCoord(ra=df["Ra_deg"].values*u.deg, dec=df["Dec_deg"].values*u.deg, frame="icrs")
  df["gal_l"] = coords.galactic.l.deg
  df["gal_b"] = coords.galactic.b.deg

  # 2. Seleksi Spasial (Pra-registrasi r <= 5.0 deg)
  from src.utils import angsep
  df["psi_target"] = angsep(df["Ra_deg"], df["Dec_deg"], 77.358, 5.693)
  df_txs = df[df["psi_target"] <= 5.0].copy()

  # 3. Pembangkitan 3 Gambar Tonggak M1
  # Fig 01: Histogram Energi
  plt.figure(figsize=(6, 4))
  plt.hist(df_txs["log10_Ereco"], bins=20, edgecolor="black", alpha=0.7)
  plt.xlabel(r"$\log_{10}(E_{\mathrm{reco}} / \mathrm{GeV})$")
  plt.ylabel("Jumlah Event")
  plt.savefig("../results/figures/fig01_distribusi_energi.pdf", bbox_inches="tight")

  # Fig 02: Peta Spasial Lokal
  # Plot scatter bola langit dengan lingkaran batas 5 derajat dan posisi TXS
  # Fig 03: Diagram Scatter MJD vs log10(Ereco)
  ```
* **Input:** `data/processed/events_clean.parquet`.
* **Output:**
  - `results/figures/fig01_distribusi_energi.pdf`
  - `results/figures/fig02_peta_langit_txs.pdf`
  - `results/figures/fig03_mjd_vs_energi.pdf`
* **Kait Laporan:** Bab 2 (Data: Gambar 1, Gambar 2, dan Gambar 3).

---

#### 4. `notebooks/03_estimasi_latar.ipynb`
* **Peran:** Ekstraksi *livetime* musim dan normalisasi laju latar belakang lokal.
* **Alur Eksekusi:**
  1. Memuat parameter *livetime* (hari) dan densitas event per $\text{deg}^2$ dari `list_of_samples.txt`.
  2. Menghitung laju latar belakang stabil per musim:
     $$R_{\text{bkg}}^s = \frac{N_{\text{musim}}^{\text{on-source}}}{\text{Livetime}^s}$$
  3. Memetakan waktu kalender ke waktu operasional detektor aktif (*effective livetime accumulation*).
  4. Membangun kurva jumlah kumulatif event terhadap MJD dan membandingkannya dengan garis ekspektasi latar belakang stabil (menunjukkan deviasi/tanjakan curam pada akhir 2014).
* **Pseudocode:**
  ```python
  # 1. Parsing list_of_samples.txt untuk mengekstrak Livetime (hari) tiap musim
  livetime_dict = parse_samples("../data/raw/txs_0506/.../list_of_samples.txt")

  # 2. Hitung laju latar rata-rata per musim di dalam radius r <= 5.0 deg
  rates = {}
  for musim, sub in df_txs.groupby("musim"):
      t_live = livetime_dict[musim]
      rates[musim] = {"n_events": len(sub), "livetime_days": t_live, "rate_per_day": len(sub)/t_live}

  # Simpan bkg_rates.json
  save_json(rates, "../data/processed/bkg_rates.json")

  # 3. Plotting Kurva Kumulatif Waktu
  # Urutkan event berdasarkan MJD, plot kurva tangga akumulasi event observasi vs garis linier latar belakang
  fig.savefig("../results/figures/fig04_kurva_kumulatif_mjd.pdf")
  ```
* **Input:**
  - `data/processed/events_clean.parquet`.
  - `data/raw/txs_0506/.../list_of_samples.txt`.
* **Output:**
  - `data/processed/bkg_rates.json`.
  - `results/figures/fig04_kurva_kumulatif_mjd.pdf`.
* **Kait Laporan:** Bab 3 (Metode: Karakterisasi latar belakang) dan Bab 4 (Hasil: Gambar 4 kurva kumulatif).

---

#### 5. `notebooks/04_inferensi_statistik.ipynb`
* **Peran:** Pemindaian grid 2D jendela waktu Poisson dan perhitungan komparasi *time-integrated* vs *time-dependent*.
* **Alur Eksekusi:**
  1. Memuat event dalam radius $5{,}0^\circ$ dan `bkg_rates.json`.
  2. Membangun grid pemindaian parameter:
     - Waktu pusat $t_0 \in [\text{MJD } 54567, 58057]$
     - Lebar jendela $\Delta t \in [10, 300]\text{ hari}$
  3. Untuk setiap pasangan $(t_0, \Delta t)$, hitung:
     - $k$: Jumlah event teramati di dalam $[t_0, t_0+\Delta t]$.
     - $\mu_b$: Ekspektasi latar belakang ternormalisasi *livetime* musim.
     - $p_{\text{lokal}} = P(N \ge k \mid \mu_b)$ (Poisson survival function).
  4. Mengidentifikasi jendela optimal dengan $p_{\text{lokal, min}}$ serta menaksir jumlah event sinyal flare: $\hat{n}_s = k - \mu_b$.
  5. **Komparasi Wajib (Panduan Bab 9.5 D2 Poin 5):**
     - Hitung signifikansi *time-integrated* seluruh 9,5 tahun ($N_{\text{tot}}, \mu_{b,\text{tot}} \to p_{\text{time-int}}, \sigma_{\text{time-int}}$).
     - Bandingkan dengan signifikansi *time-dependent*.
  6. Menguji *Null Test* sintetik (Gerbang Mutu G2).
* **Pseudocode:**
  ```python
  from scipy.stats import poisson
  from scipy.special import pdtrc

  # 1. Grid pemindaian 2D
  t0_grid = np.arange(54600, 58000, 5.0)
  dt_grid = np.arange(10, 300, 5.0)

  best_p = 1.0
  best_params = {}

  for dt in dt_grid:
      for t0 in t0_grid:
          k = count_events(df_txs, t0, t0 + dt)
          mu_b = compute_mu_b(t0, dt, rates)
          if mu_b <= 0 or k == 0: continue
          p_val = pdtrc(k - 1, mu_b) # P(X >= k)
          if p_val < best_p:
              best_p = p_val
              best_params = {"t0": t0, "dt": dt, "k": k, "mu_b": mu_b, "ns_hat": k - mu_b, "p_lokal_min": p_val}

  # 2. Hitung Time-Integrated (9.5 tahun)
  k_tot = len(df_txs)
  mu_tot = sum_mu_all_seasons(rates)
  p_time_int = pdtrc(k_tot - 1, mu_tot)
  sigma_time_int = norm.isf(p_time_int)

  # 3. Simpan Hasil
  save_json(best_params, "../data/processed/flare_best_window.json")
  save_json({
      "time_integrated": {"k": k_tot, "mu_b": mu_tot, "p_val": p_time_int, "sigma": sigma_time_int},
      "time_dependent_local": best_params
  }, "../data/processed/time_integrated_vs_dependent.json")

  # 4. Heatmap Lanskap 2D p-value
  plt.savefig("../results/figures/fig05_scan_jendela_waktu.pdf")
  ```
* **Input:**
  - `data/processed/events_clean.parquet`.
  - `data/processed/bkg_rates.json`.
* **Output:**
  - `data/processed/flare_best_window.json`.
  - `data/processed/time_integrated_vs_dependent.json`.
  - `results/figures/fig05_scan_jendela_waktu.pdf`.
* **Kait Laporan:** Bab 3 (Metode: Scan jendela Poisson) dan Bab 4 (Hasil: Parameter flare & perbandingan time-integrated).

---

#### 6. `notebooks/05_ketidakpastian.ipynb`
* **Peran:** Koreksi *trial factor* via *in-season time scrambling* Monte Carlo ($M \ge 1.000$) dan uji kepekaan radius.
* **Alur Eksekusi:**
  1. Memuat parameter jendela optimal teramati ($p_{\text{lokal, min}}$).
  2. Menetapkan seed numerik acak (`SEED = 42`).
  3. Membangun algoritma *in-season time scrambling*:
     - Acak nilai `MJD` event secara seragam **hanya di dalam rentang $[MJD_{\min}, MJD_{\max}]$ pada musim yang sama**.
     - Koordinat posisi $(\alpha, \delta)$ dan karakteristik energi dipertahankan.
  4. Jalankan ulang pemindaian jendela pada setiap realisasi acak dan simpan $p_{\min}^{\text{scrambled}}$ ($M = 1.000\times$).
  5. Hitung $p$-value *post-trial* empiris dan konversikan ke signifikansi deviasi standar Gauss ($\sigma$):
     $$p_{\text{post-trial}} = \frac{\sum I(p_{\min}^{\text{scrambled}} \le p_{\text{lokal, min}}) + 1}{M + 1}, \quad Z = \Phi^{-1}(1 - p_{\text{post-trial}})$$
  6. **Uji Kepekaan Sistematis:** Ulangi pipeline pada variasi radius $r = 4{,}0^\circ$ dan $r = 6{,}0^\circ$ untuk membuktikan kekokohan hasil.
* **Pseudocode:**
  ```python
  rng = np.random.default_rng(42)
  M = 1000
  p_scrambled_min = np.empty(M)

  for i in range(M):
      df_scrambled = df_txs.copy()
      for musim, idx in df_txs.groupby("musim").groups.items():
          t_min, t_max = season_bounds[musim]
          df_scrambled.loc[idx, "MJD"] = rng.uniform(t_min, t_max, size=len(idx))
      
      # Jalankan scan cepat pada data scrambled
      p_scrambled_min[i] = fast_scan_pmin(df_scrambled, rates)

  p_post_trial = (np.sum(p_scrambled_min <= best_params["p_lokal_min"]) + 1) / (M + 1)
  sigma = norm.isf(p_post_trial)

  # Simpan hasil utama
  hasil_utama = {
      "p_lokal_min": best_params["p_lokal_min"],
      "p_post_trial": p_post_trial,
      "sigma_post_trial": sigma,
      "M_scrambles": M,
      "best_window": best_params
  }
  save_json(hasil_utama, "../results/tables/hasil_utama.json")

  # Plot histogram distribusi trial null vs observasi
  plt.savefig("../results/figures/fig06_distribusi_trial_null.pdf")
  ```
* **Input:**
  - `data/processed/events_clean.parquet`.
  - `data/processed/bkg_rates.json`.
  - `data/processed/flare_best_window.json`.
  - `data/processed/time_integrated_vs_dependent.json`.
* **Output:**
  - `results/tables/hasil_utama.json`.
  - `results/figures/fig06_distribusi_trial_null.pdf`.
* **Kait Laporan:** Bab 3 (Metode: Scrambling), Bab 4 (Hasil: Signifikansi $\sigma$), dan Bab 6 (Diskusi: Kepekaan radius).

---

#### 7. `notebooks/06_validasi.ipynb`
* **Peran:** Pemenuhan Gerbang Mutu G3 (validasi kuantitatif vs data publikasi resmi *Science 2018*).
* **Alur Eksekusi:**
  1. Memuat tabel resmi kolaborasi IceCube dari `Fig_S4_tabulated.txt` (kurva kumulatif) dan `Fig_S5_tabulated.txt` (profil flare).
  2. Melakukan *overlay plot* antara kurva rekonstruksi tim kami terhadap kurva resmi *Science 2018*.
  3. Menghitung residual/selisih kuantitatif (waktu awal $t_0$, durasi $\Delta t$, jumlah event sinyal $\hat{n}_s$, dan signifikansi $\sigma$).
  4. Menyusun tabel validasi ilmiah format LaTeX (`results/tables/tabel_validasi.tex`) disertai justifikasi fisis atas selisih yang muncul (efek binning data publik vs per-event likelihood internal).
* **Pseudocode:**
  ```python
  # 1. Pemuatan data acuan Science 2018
  df_s4 = pd.read_csv("../data/raw/txs_0506/.../Fig_S4_tabulated.txt", sep=r"\s+", comment="#")
  df_s5 = pd.read_csv("../data/raw/txs_0506/.../Fig_S5_tabulated.txt", sep=r"\s+", comment="#")

  # 2. Overlay Plotting
  fig, ax = plt.subplots(figsize=(7, 4))
  ax.plot(df_s4["MJD"], df_s4["Cumulative_Events"], "k--", label="Science 2018 (Acuan Resmi)")
  ax.step(our_mjd, our_cum_events, "b-", where="post", label="Rekonstruksi Kelompok D3")
  ax.legend()
  fig.savefig("../results/figures/fig07_validasi_science2018.pdf")

  # 3. Format Tabel LaTeX Validasi
  tabel_tex = r"""\begin{table}[h]
  \centering
  \begin{tabular}{lcccc}
  \hline
  Parameter & Hasil Kelompok & Acuan Science 2018 & Selisih & Penjelasan Fisis \\
  \hline
  Pusat Flare (MJD) & ... & 56937--57096 & ... & Resolusi grid pemindaian \\
  Durasi $\Delta t$ (hari) & ... & 158 hari & ... & Koreksi batas jendela \\
  Kelebihan Sinyal $\hat{n}_s$ & ... & 13 $\pm$ 5 & ... & Likelihood Poisson sederhana \\
  Signifikansi $\sigma$ & ... & $\sim 3{,}5\sigma$ & ... & Data publik terbinning \\
  \hline
  \end{tabular}
  \end{table}"""
  with open("../results/tables/tabel_validasi.tex", "w") as f:
      f.write(tabel_tex)
  ```
* **Input:**
  - `results/tables/hasil_utama.json`.
  - `data/raw/txs_0506/.../Fig_S4_tabulated.txt`.
  - `data/raw/txs_0506/.../Fig_S5_tabulated.txt`.
* **Output:**
  - `results/figures/fig07_validasi_science2018.pdf`.
  - `results/tables/tabel_validasi.tex`.
* **Kait Laporan:** Bab 5 (Validasi: Tabel 1 dan Gambar 7).

---

#### 8. `notebooks/07_interpretasi_fisika.ipynb`
* **Peran:** Sintesis fisika fotohadronik ($p\gamma$), korelasi multi-messenger, dan jawaban formal seluruh pertanyaan wajib.
* **Alur Eksekusi:**
  1. Mengumpulkan seluruh parameter akhir dari D1 dan D2 ke dalam ringkasan komprehensif.
  2. Menghubungkan temuan semburan neutrino 2014–2015 dengan kerangka teoritis interaksi proton-foton ($p + \gamma \to \Delta^+ \to n + \pi^+ / p + \pi^0$).
  3. Memformulasikan jawaban terstruktur atas **Pertanyaan Wajib Umum Bab 9.1** (keterbatasan binning data publik) dan **4 Pertanyaan Wajib Jalur D Bab 9.5** (trial jendela, *in-season scrambling*, batasan klaim gamma-neutrino, efek tepi *cross-match*).
  4. Ekspor ringkasan fisis ke `results/tables/ringkasan_fisis.json`.
* **Pseudocode:**
  ```python
  # Sintesis narasi jawaban ilmiah terstruktur
  jawaban_fisis = {
      "umum_bab_9_1": "Keterbatasan binning kasar respons detektor dan dampaknya pada konservatisme signifikansi...",
      "d2_q1_trial_window": "Pemilihan jendela t0 dan dt setelah melihat kurva kumulatif memunculkan trial factor...",
      "d2_q2_in_season_rationale": "Analisis time-dependent menaikkan rasio S/B; scrambling in-season menjaga struktur livetime musiman detektor...",
      "d2_q3_gamma_neutrino_limits": "Korelasi temporal mendukung pgamma, tetapi proses leptonik (SSC) tidak dapat disingkirkan dari 1 sumber...",
      "d1_q1_boundary_effect": "Luasnya kontur kesalahan memperbesar probabilitas pencocokan acak (background chance match)..."
  }
  save_json(jawaban_fisis, "../results/tables/ringkasan_fisis.json")
  ```
* **Input:** Seluruh berkas JSON pada `results/tables/` dan `data/processed/`.
* **Output:** `results/tables/ringkasan_fisis.json`.
* **Kait Laporan:** Bab 1 (Pendahuluan), Bab 6 (Diskusi & Keterbatasan), dan Bab 7 (Kesimpulan).

---

### MODUL SUB-JALUR D1: KATALOG ALERT ICECAT-1 & CROSS-MATCH SPASIAL

#### 9. `notebooks/D1_01_icecat_audit.ipynb`
* **Peran:** Audit 348 alert katalog ICECAT-1 dan pembuatan 4 Gambar Distribusi Wajib D1.
* **Alur Eksekusi:**
  1. Membaca berkas `IceCube_Gold_Bronze_Tracks.csv`.
  2. Audit kualitas data: memeriksa jumlah event (348 baris), rentang MJD, koordinat $(\alpha, \delta)$, nilai *signalness*, dan luas daerah kesalahan (*error area* derajat persegi).
  3. Konversi koordinat ekuator ke lintang/bujur galaktik $(l, b)$.
  4. Membangun **4 Gambar Distribusi Wajib D1**:
     - **Fig D1-01:** Histogram distribusi energi rekonstruksi alert.
     - **Fig D1-02:** Distribusi parameter *signalness* (komparasi kategori Gold vs Bronze).
     - **Fig D1-03:** Distribusi luas daerah kesalahan sudut 90% containment.
     - **Fig D1-04:** Peta bola langit sebaran alert dalam koordinat galaktik.
* **Pseudocode:**
  ```python
  df_alert = pd.read_csv("../data/raw/icecat_1/IceCube_Gold_Bronze_Tracks.csv")
  assert len(df_alert) == 348, "Jumlah alert ICECAT-1 tidak lengkap!"

  # Ekspor data bersih
  df_alert.to_parquet("../data/processed/icecat_clean.parquet", index=False)

  # 1. Fig D1-01: Distribusi Energi
  plt.hist(df_alert["ENERGY"], bins=25, edgecolor="black")
  plt.savefig("../results/figures/d1_fig01_distribusi_energi.pdf")

  # 2. Fig D1-02: Distribusi Signalness (Gold vs Bronze)
  # 3. Fig D1-03: Distribusi Luas Daerah Kesalahan (Error Area)
  # 4. Fig D1-04: Peta Langit Galaktik Alert (Mollweide)
  ```
* **Input:** `data/raw/icecat_1/IceCube_Gold_Bronze_Tracks.csv`.
* **Output:**
  - `data/processed/icecat_clean.parquet`.
  - `results/figures/d1_fig01_distribusi_energi.pdf`.
  - `results/figures/d1_fig02_distribusi_signalness.pdf`.
  - `results/figures/d1_fig03_distribusi_error_area.pdf`.
  - `results/figures/d1_fig04_peta_langit_galaktik.pdf`.
* **Kait Laporan:** Bab 2 (Data: Sub-bab karakteristik alert ICECAT-1).

---

#### 10. `notebooks/D1_02_crossmatch.ipynb`
* **Peran:** Pencocokan spasial koordinat alert ICECAT-1 terhadap katalog sumber sinar gamma Fermi-LAT 4FGL-DR4 yang telah dipra-registrasikan.
* **Alur Eksekusi:**
  1. Memuat alert ICECAT-1 bersih dan katalog sumber Fermi-LAT 4FGL-DR4.
  2. Menerapkan aturan seleksi pra-registrasi (`logs/rencana_analisis.md`): menyaring sumber kelas blazar (`bll`, `fsrq`, `bcu`).
  3. Untuk setiap alert $i$, hitung jarak sudut pemisahan $\psi_{ij}$ ke setiap sumber katalog $j$ menggunakan formula cosinus bola `angsep`.
  4. Identifikasi sumber yang berada di dalam kontur kesalahan alert: $\psi_{ij} \le r_{\text{err}, i}$.
  5. Menghitung total alert terasosiasi teramati ($N_{\text{cocok}}^{\text{obs}}$) dengan kebijakan *unique matched alert*.
  6. Memvisualisasikan peta bola langit lokasi kecocokan spasial.
* **Pseudocode:**
  ```python
  from src.utils import angsep

  df_alert = pd.read_parquet("../data/processed/icecat_clean.parquet")
  df_fermi = load_fermi_catalog("../data/raw/fermi_4fgl/4FGL_DR4.csv")
  df_blazars = df_fermi[df_fermi["CLASS"].isin(["bll", "fsrq", "bcu"])].copy()

  matches = []
  for _, alert in df_alert.iterrows():
      psi = angsep(alert["RA"], alert["DEC"], df_blazars["RA"], df_blazars["DEC"])
      matched_sources = df_blazars[psi <= alert["ERROR_RADIUS_90"]]
      if len(matched_sources) > 0:
          matches.append({
              "alert_name": alert["NAME"],
              "n_sources": len(matched_sources),
              "sources": matched_sources["SOURCE_NAME"].tolist()
          })

  n_cocok_obs = len(matches)
  save_json({"n_cocok_obs": n_cocok_obs, "matched_alerts": matches}, "../data/processed/matches_observed.json")

  # Peta bola langit pasangan alert-sumber
  plt.savefig("../results/figures/d1_peta_crossmatch.pdf")
  ```
* **Input:**
  - `data/processed/icecat_clean.parquet`.
  - `logs/rencana_analisis.md`.
  - Berkas katalog Fermi 4FGL.
* **Output:**
  - `data/processed/matches_observed.json`.
  - `results/figures/d1_peta_crossmatch.pdf`.
* **Kait Laporan:** Bab 3 (Metode: Prosedur cross-match) dan Bab 4 (Hasil: Pasangan alert-sumber).

---

#### 11. `notebooks/D1_03_ra_scrambling.ipynb`
* **Peran:** Pengujian signifikansi spasial korelasi alert via pengacakan Right Ascension Monte Carlo ($M \ge 1.000$).
* **Alur Eksekusi:**
  1. Memuat alert ICECAT-1 dan nilai teramati $N_{\text{cocok}}^{\text{obs}}$.
  2. Menetapkan seed numerik (`SEED = 42`).
  3. Membangun simulasi Monte Carlo:
     - Acak nilai Right Ascension alert secara seragam: $\alpha \sim \text{Uniform}[0^\circ, 360^\circ)$.
     - Deklinasi ($\delta$) dan ukuran daerah kesalahan ($r_{\text{err}}$) dipertahankan identik.
  4. Jalankan algoritma *cross-match* pada setiap data teracak dan catat $N_{\text{cocok}}^{\text{scrambled}}$ ($M = 1.000\times$).
  5. Hitung ekspektasi latar belakang $\langle N_{\text{cocok}} \rangle$ dan $p$-value spasial D1:
     $$p\text{-value} = \frac{\sum I(N_{\text{cocok}}^{\text{scrambled}} \ge N_{\text{cocok}}^{\text{obs}}) + 1}{M + 1}$$
  6. Membuat histogram distribusi null hasil pengacakan dengan garis penanda nilai observasi.
* **Pseudocode:**
  ```python
  rng = np.random.default_rng(42)
  M = 1000
  n_scrambled = np.empty(M)

  for m in range(M):
      df_alert_scrambled = df_alert.copy()
      df_alert_scrambled["RA"] = rng.uniform(0.0, 360.0, size=len(df_alert))
      n_scrambled[m] = count_matches(df_alert_scrambled, df_blazars)

  p_val_d1 = (np.sum(n_scrambled >= n_cocok_obs) + 1) / (M + 1)

  hasil_d1 = {
      "n_cocok_obs": n_cocok_obs,
      "n_cocok_exp_mean": float(np.mean(n_scrambled)),
      "n_cocok_exp_std": float(np.std(n_scrambled)),
      "p_value": p_val_d1,
      "M_scrambles": M
  }
  save_json(hasil_d1, "../results/tables/hasil_d1_crossmatch.json")

  # Plot histogram scrambling D1
  fig, ax = plt.subplots(figsize=(6, 4))
  ax.hist(n_scrambled, bins=15, edgecolor="black", alpha=0.7, label="Distribusi Null (RA Scrambled)")
  ax.axvline(n_cocok_obs, color="red", linestyle="--", linewidth=2, label=f"Observasi ($N={n_cocok_obs}$)")
  ax.legend()
  fig.savefig("../results/figures/d1_fig05_histogram_scrambling_ncocok.pdf")
  ```
* **Input:**
  - `data/processed/icecat_clean.parquet`.
  - `data/processed/matches_observed.json`.
* **Output:**
  - `results/tables/hasil_d1_crossmatch.json`.
  - `results/figures/d1_fig05_histogram_scrambling_ncocok.pdf`.
* **Kait Laporan:** Bab 4 (Hasil: Signifikansi spasial alert) dan Bab 6 (Diskusi: Efek pencocokan acak).

---

## ⚙️ Ringkasan Konvensi Teknis & Struktur Data

| Komponen | Spesifikasi / Konvensi |
|---|---|
| **Sistem Koordinat** | ICRS / J2000 (Asensio Rekta $\alpha \in [0^\circ, 360^\circ]$, Deklinasi $\delta \in [-90^\circ, +90^\circ]$) |
| **Satuan Waktu** | Modified Julian Date (MJD), 1 hari = 86.400 detik |
| **Satuan Energi** | $\log_{10}(E_{\text{reco}} / \mathrm{GeV})$ |
| **Format Serialisasi Data Bersih** | Apache Parquet (`.parquet`) dengan kompresi Snappy untuk efisiensi I/O |
| **Format Parameter Numerik** | JSON (`indent=2`) pada `data/processed/` dan `results/tables/` |
| **Format Gambar Ilmiah** | PDF vektor (`results/figures/*.pdf`, 300 DPI, label sumbu baku KaTeX) |
| **Reproduksibilitas Acak** | `np.random.default_rng(seed=42)` dikunci seragam di seluruh simulasi Monte Carlo |

