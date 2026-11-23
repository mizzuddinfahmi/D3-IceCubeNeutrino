# 📝 Log Kerja Kelompok — Proyek Neutrino IceCube (Jalur D3)

## Minggu 1: Fondasi Data, Audit, dan Lingkungan Komputasi

### Pertemuan 1 — 21 November 2026 | Durasi: 90 menit
**Hadir:**
1. Muhammad Izzuddin Fahmi (182221011) — Koordinator & Integrator
2. Muhammad Azzam Rahmadani (182221041) — Analis Data D1/D2
3. Mochammad Adriansyah Al Rizki (182231047) — Analis Statistik
4. Muhammad Salman Salim Barabud (182231057) — Analis Fisika / QA

**Yang dikerjakan:**
1. Penyelarasan dokumen perencanaan ([`MASTERPLAN.md`](../MASTERPLAN.md)) dan materi pembelajaran ([`ROADMAP_JALUR_D.md`](../ROADMAP_JALUR_D.md)) terhadap ketentuan resmi [Panduan Proyek](../Panduan_Proyek_Neutrino_IceCube_4Minggu.md).
2. Penyusunan dan penguncian dokumen komitmen pra-registrasi ([`logs/rencana_analisis.md`](rencana_analisis.md)) untuk Sub-Jalur D1 (katalog Fermi-LAT 4FGL-DR4) dan D2 (radius pencarian TXS $r \le 5{,}0^\circ$).
3. Pembuatan dokumen arsitektur dan spesifikasi notebook ([`notebooks/README.md`](../notebooks/README.md)) mencakup 11 berkas notebook.
4. Perumusan dan penetapan artefak baku SOP Siklus Eksekusi Notebook.
5. **Konstruksi dan Eksekusi Penuh:** [`notebooks/00_test_environment.ipynb`](../notebooks/00_test_environment.ipynb):
   - Audit versi Python (3.12.3) dan dependensi numerik (`numpy 2.5.4`, `scipy 1.18.1`, `pandas 3.1.1`, `astropy 8.0.2`, `matplotlib 3.11.2`, `pyarrow 26.0.1`).
   - Unit test modul [`src/utils.py`](../src/utils.py): formula astrometri `angsep()` (pemisahan ekuator-kutub = $90{,}0^\circ$), uji titik identik TXS ($0{,}0^\circ$), konversi signifikansi Gauss ($3\sigma \approx 0{,}00135$).
   - Uji formulasi Poisson numerik (`scipy.special.pdtrc`).
   - Pembuatan dan verifikasi kanvas uji visualisasi: [`results/figures/test_env.png`](../results/figures/test_env.png).

**Keputusan:**
- Lingkungan komputasi dinyatakan **stabil 100%** dan siap digunakan untuk pemrosesan data nyata.
- Struktur folder luaran (`data/processed/`, `results/figures/`, `results/tables/`) telah terstandarisasi.
- Seluruh eksekusi notebook wajib mengikuti SOP siklus 5 tahap.

**Tugas berikutnya (Menuju Gerbang Mutu G1):**
| Siapa | Apa | Tenggat |
|---|---|---|
| Azzam & Salman | Eksekusi `notebooks/01_akuisisi_audit_data.ipynb` (audit 6 musim TXS & pembentukan `events_clean.parquet`) | 21 Nov 2026 |
| Azzam & Salman | Eksekusi `notebooks/D1_01_icecat_audit.ipynb` (audit 348 alert ICECAT-1 & 4 gambar distribusi) | 21 Nov 2026 |
| Fahmi & Adriansyah | Verifikasi pemenuhan Gerbang G1 di `logs/data_quality_log.md` | 21 Nov 2026 |

---

## Minggu 2: Model dan Pipeline End-to-End
*(Akan diperbarui pada fase pengerjaan Minggu 2)*

---

## Minggu 3: Analisis Penuh, Ketidakpastian, dan Validasi
*(Akan diperbarui pada fase pengerjaan Minggu 3)*

---

## Minggu 4: Replikasi Silang, Laporan Akhir, dan Simposium
*(Akan diperbarui pada fase pengerjaan Minggu 4)*
