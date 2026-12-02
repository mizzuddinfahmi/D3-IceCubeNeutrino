# D3-IceCubeNeutrino

Spatial cross-match analysis between high-energy neutrino alert tracks from **IceCube ICECAT-1** (348 alerts, 2011–2023) and gamma-ray blazars from **Fermi-LAT 4FGL-DR4** (3,933 blazars).

> **Course:** Particle Physics (Fisika Partikel) — Department of Physics, Faculty of Science and Technology, Universitas Airlangga  
> **Track:** D1 — ICECAT-1 Alert Catalog & Astrophysical Source Cross-Match  
> **Group:** D3 | **Lecturer:** Andi Hamim Zaidan, S.Si., M.Sc., Ph.D.

---

## Overview

This repository contains the reproducible data analysis pipeline, Monte Carlo RA-scrambling simulations, validation benchmarks against the official ICECAT-1 publication (Abbasi *et al.*, *ApJS* 269, 25, 2023), and LaTeX sources for the final report and symposium poster.

### Key Results

| Metric | Value | Notes |
|---|---|---|
| ICECAT-1 alerts analyzed | `348` | 2011–Oct 2023 (`275` in 2011–2020 matches ApJS 2023 Table 1 exactly) |
| Fermi-LAT 4FGL-DR4 blazars | `3,933` | Pre-registered classes: `bcu` (1,623), `bll` (1,490), `fsrq` (820) |
| Observed unique matched alerts ($N_{\text{cocok}}^{\text{obs}}$) | `160 / 348` (`45.98% ± 2.72%`) | Using area-equivalent $r_{90}$ (693 total pairs) |
| RA-scrambling null expectation ($M = 10{,}000$, `SEED=42`) | `170.5 ± 7.2` | One-sided $p = 0.935 \pm 0.003$ ($Z = -1.51\sigma$, consistent with chance) |
| Galactic latitude $\sin(b)$ vs. RA-scrambled null | $D = 0.045$, $p = 0.461$ | 2-sample KS test (200 realizations); explains naive isotropy deviation |
| Advanced analysis [L] best pre-trial (`Gold` $\times$ $Q_{75}$ flux) | $p_{\text{pre}} = 0.057$ ($+1.58\sigma$) | Post-trial Šidák ($K = 18$): $p_{\text{post}} = 0.654$ ($-0.40\sigma$) |
| Benchmark angular separations | `IC170922A`–TXS 0506+056: `0.113°`<br>`IC190730A`–PKS 1502+106: `0.275°` | Matches ApJS 2023 Table 3 (`0.11°` and `0.27°`) |

---

## Symposium Poster

<p align="center">
  <a href="report/poster_d3_jalur_d1.pdf">
    <img src="report/poster_d3_jalur_d1.png" alt="Poster Ilmiah A1 Kelompok D3 — Jalur D1 ICECAT-1 & Fermi-LAT 4FGL-DR4" width="600" />
  </a>
  <br />
  <em>Click the poster to open the full-resolution A1 PDF (<a href="report/poster_d3_jalur_d1.pdf">report/poster_d3_jalur_d1.pdf</a>).</em>
</p>

---

## Repository Structure

```text
.
├── README.md
├── requirements.txt
├── setup.sh
├── data/
│   ├── raw/                     # Unmodified raw datasets (ignored by Git; see Data section)
│   │   ├── icecat_1/            # IceCube_Gold_Bronze_Tracks.csv, a_README, eff_area/
│   │   ├── fermi_4fgl/          # fermilpsc_heasarc.vot.xml (4FGL-DR4)
│   │   └── txs_0506/            # TXS 0506+056 public release
│   └── processed/               # Cleaned Parquet files & matches_observed.json
├── notebooks/                   # Sequential analysis notebooks (00_ through 07_)
├── src/                         # Reusable Python utilities (utils.py, parse_icecat_table3.py)
├── results/
│   ├── figures/                 # Code-generated plots (.pdf, .png)
│   └── tables/                  # Exported JSON summaries & tabel_validasi.tex
├── logs/                        # Pre-registration, data-quality log, SHA-256 checksums, work log
├── report/                      # Final LaTeX report (8 main pages, Lampiran F), poster A1, & templates
└── doc/                         # Masterplan, replication guide, official course manual, & references
```

---

## Prerequisites

- Python `3.12+`
- `pdflatex` (TeX Live) — optional, only required to recompile `report/laporan.tex` and `report/poster_d3_jalur_d1.tex`

## Quick Start

```bash
# 1. Clone the repository
git clone git@github.com:mizzuddinfahmi/D3-IceCubeNeutrino.git
cd D3-IceCubeNeutrino

# 2. Create virtual environment and install pinned dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Verify raw data integrity (SHA-256)
sha256sum -c logs/checksum_data_mentah.txt
```

### Running the Full Pipeline

All notebooks use relative paths from the repository root and fixed random seeds (`SEED = 42`). Execute them sequentially via `jupyter execute`:

```bash
jupyter execute --inplace \
  notebooks/00_test_environment.ipynb \
  notebooks/01_akuisisi_audit_data.ipynb \
  notebooks/02_transformasi_visualisasi.ipynb \
  notebooks/03_estimasi_latar.ipynb \
  notebooks/04_inferensi_statistik.ipynb \
  notebooks/05_ketidakpastian.ipynb \
  notebooks/06_validasi.ipynb \
  notebooks/07_interpretasi_fisika.ipynb
```

| Step | Notebook | Purpose | Primary Outputs | Est. Runtime |
|:---:|---|---|---|:---:|
| 0 | `00_test_environment.ipynb` | Verify package versions & spherical geometry unit tests | `results/figures/test_env.png` | ~2 s |
| 1 | `01_akuisisi_audit_data.ipynb` | SHA-256 check & audit of 348 ICECAT-1 alerts (G0/G1) | `data/processed/icecat_clean.parquet`, `ringkasan_audit_icecat.json` | ~3 s |
| 2 | `02_transformasi_visualisasi.ipynb` | Galactic $(l, b)$ transform & 6 required plots | `results/figures/fig00`–`fig04b`, `icecat_transformed.parquet` | ~4 s |
| 3 | `03_estimasi_latar.ipynb` | Background profile $B(\delta)$ & 4FGL-DR4 blazar curation | `data/processed/fermi_4fgl_curated.parquet`, `fig04c`, `fig04d` | ~3 s |
| 4 | `04_inferensi_statistik.ipynb` | Null test, signal injection test, & observed cross-match (G2) | `data/processed/matches_observed.json`, `hasil_m2_crossmatch_awal.json`, `fig04e` | ~8 s |
| 5 | `05_ketidakpastian.ipynb` | RA scrambling ($M=10{,}000$), bootstrap, radius sensitivity, & $\sin(b)$ KS | `results/tables/hasil_d1_crossmatch.json`, `fig05`, `fig05b` | ~25 s |
| 6 | `06_validasi.ipynb` | Advanced [L] metrics, Bab 9.1 contour test, & ApJS 2023 validation | `results/tables/tabel_validasi.tex`, `hasil_validasi_d1.json`, `fig06` | ~50 s |
| 7 | `07_interpretasi_fisika.ipynb` | Photohadronic ($p\gamma$) physics, PMNS oscillation, & required Q&A | `results/tables/ringkasan_interpretasi_dan_kunci.json` | ~3 s |

**Total sequential runtime:** ~1.5–2 minutes on a standard laptop CPU.

### Recompiling LaTeX Deliverables

```bash
cd report
pdflatex -interaction=nonstopmode laporan.tex
pdflatex -interaction=nonstopmode laporan.tex
pdflatex -interaction=nonstopmode poster_d3_jalur_d1.tex
```

---

## Data Sources & Integrity

Raw data files are excluded from Git (`.gitignore`) due to size. Obtain them from the official releases and verify checksums against [`logs/checksum_data_mentah.txt`](logs/checksum_data_mentah.txt):

- **IceCube ICECAT-1:** Harvard Dataverse (`doi:10.7910/DVN/SCRUCD`), `IceCube_Gold_Bronze_Tracks.csv` (2011–Oct 2023, 348 alerts).
- **Fermi-LAT 4FGL-DR4:** HEASARC `fermilpsc` VOTable (`fermilpsc_heasarc.vot.xml`, 7,195 total sources; 3,933 blazars).

---

## Reports & Documentation

- **Final Report (PDF):** [`report/laporan.pdf`](report/laporan.pdf) (10 pages A4: 1 cover + 8 main-body pages + 1 appendix, compliant with Lampiran F)
- **Symposium Poster (A1 Portrait):** [`report/poster_d3_jalur_d1.pdf`](report/poster_d3_jalur_d1.pdf)
- **Pre-Registration:** [`logs/rencana_analisis.md`](logs/rencana_analisis.md)
- **Data-Quality Log:** [`logs/data_quality_log.md`](logs/data_quality_log.md)
- **Replication Package (for Group D1):** [`doc/PAKET_REPLIKASI_D1.md`](doc/PAKET_REPLIKASI_D1.md) & [`report/laporan_replikasi_lampiran_e.md`](report/laporan_replikasi_lampiran_e.md)
- **Project Masterplan & Work Log:** [`doc/MASTERPLAN.md`](doc/MASTERPLAN.md), [`logs/log_kerja.md`](logs/log_kerja.md)

---

## Team (Group D3)

| Name | NIM | Role |
|---|:---:|---|
| Muhammad Izzuddin Fahmi | 182221011 | Coordinator & Integration |
| Muhammad Azzam Rahmadani | 182221041 | Primary Data Analyst (ICECAT-1 & Astrometry) |
| Mochammad Adriansyah Al Rizki | 182231047 | Statistical Analyst (Cross-Match & RA Scrambling) |
| Muhammad Salman Salim Barabud | 182231057 | Physics Analyst (Fermi-LAT & Multi-Messenger) |
| Wanda Aisyah | 182231021 | Quality Assurance & Replication |

---

## References

1. IceCube Collaboration (R. Abbasi *et al.*), *IceCat-1: The IceCube Event Catalog of Alert Tracks*, ApJS **269**, 25 (2023), `arXiv:2304.01174`.
2. IceCube Collaboration, *IceCat-1 Dataset Release*, Harvard Dataverse, `doi:10.7910/DVN/SCRUCD` (2023).
3. Fermi-LAT Collaboration (S. Abdollahi *et al.* / J. Ballet *et al.*), *4FGL-DR4*, ApJS **247**, 33 (2020); `arXiv:2307.12546` (2023).
4. IceCube, Fermi-LAT, MAGIC Collaborations *et al.*, *Multimessenger observations of a flaring blazar coincident with high-energy neutrino IceCube-170922A*, Science **361**, eaat1378 (2018).
5. Astropy Collaboration, *The Astropy Project (v5.0)*, ApJ **935**, 167 (2022).
