# Rencana Analisis Jalur D (Pra-Registrasi)

**Jalur Analisis:** Jalur D — Alert Real-Time dan Analisis Domain Waktu (*Time-Domain Neutrino Astrophysics*)  
**Topik Terpadu:** Investigasi Multi-Messenger Katalog Alert ICECAT-1 dan Semburan Neutrino (*Neutrino Flare*) Blazar TXS 0506+056  
**Kelompok:** D  
**Tanggal Pra-Registrasi:** 18 November 2026  

---

## 🎯 Pertanyaan Penelitian Kelompok
1. **D1 (Katalog Alert ICECAT-1)**: Bagaimana sebaran energi, *signalness*, dan galat sudut rekonstruksi dari 348 alert *Gold* dan *Bronze* pada katalog ICECAT-1, serta bagaimana karakteristik fisik peristiwa pemicu **IC170922A** yang mengawali era astronomi multi-messenger?
2. **D2 (Domain Waktu TXS 0506+056)**: Apakah analisis domain waktu (*time-dependent window scanning*) pada data arsip IceCube 9.5 tahun (2008–2017) membuktikan adanya ekses semburan neutrino independen sebelum alert IC170922A pada koordinat blazar TXS 0506+056?
3. **Komparasi Statistik**: Berapa peningkatan sensitivitas signifikansi statistik antara analisis *time-dependent* terhadap analisis *time-integrated*, setelah memperhitungkan koreksi *trial factor* musiman (*in-season time scrambling*)?

---

## 📍 Objek Sumber Target
| Sumber Astrofisika | Tipe Objek | Asensio Rekta ($\alpha$) | Deklinasi ($\delta$) | Redshift ($z$) | Referensi |
|---|---|:---:|:---:|:---:|---|
| **TXS 0506+056** | BL Lac Blazar | $77.36^\circ$ | $+5.69^\circ$ | $0.3365$ | *Science* 361, 147 (2018) |
| **IC170922A** | Alert Emas (GFU-Gold) | $77.43^\circ$ | $+5.79^\circ$ | — | ICECAT-1 (Entry \#180, MJD 58018) |

---

## ❓ Pertanyaan Wajib Jalur D (Panduan Bab 9.5 & Bab 9.1)

### Pertanyaan Wajib Sub-Jalur D1:
- [ ] **D1-Q1**: Mengapa daerah kesalahan posisi yang luas membuat *cross-matching* mudah "berhasil" secara kebetulan?
- [ ] **D1-Q2**: Berapa banyak katalog dan seleksi yang dicoba, dan bagaimana hal tersebut memengaruhi interpretasi *p-value*?
- [ ] **D1-Q3**: Apa arti fisis dari parameter *signalness*, dan mengapa ia bukan probabilitas bahwa suatu alert berasal dari sumber astrofisika tertentu?

### Pertanyaan Wajib Sub-Jalur D2:
- [ ] **D2-Q1**: Mengapa pemilihan jendela waktu $[t_0, t_0+\Delta t]$ setelah melihat data merupakan bentuk *trial* (*look-elsewhere effect*) yang wajib dikoreksi?
- [ ] **D2-Q2**: Mengapa analisis *time-dependent* dapat jauh lebih peka mendeteksi sumber yang berkilat (*flaring sources*), dan mengapa pengacakan waktu (*time scrambling*) harus dilakukan di dalam musim (*in-season*)?
- [ ] **D2-Q3**: Apa yang dapat dan tidak dapat disimpulkan tentang hubungan neutrino dengan kilatan sinar-gamma dari satu sumber tunggal?

### Pertanyaan Wajib Umum Bab 9.1:
- [ ] **Umum-Q1**: Informasi apa yang hilang karena respons detektor dirilis dalam bentuk terbinning, dan bagaimana kehilangan itu tampak pada hasil kelompok kami?

---

## 📝 Catatan Keputusan Analisis (Pra-Registrasi)

| Tanggal | Parameter / Keputusan Analisis | Nilai yang Ditetapkan | Alasan Fisis / Metodologis | Status Keputusan |
|:---:|---|:---:|---|:---:|
| 18/11/2026 | Radius seleksi spasial TXS 0506+056 | $r \le 5.0^\circ$ | Mencakup PSF instrumen tanpa menelan latar atmosfer berlebih | **Sebelum lihat data** |
| 18/11/2026 | Rentang pemindaian pusat waktu ($t_0$) | $\text{MJD } 54500 - 58000$ | Meliputi seluruh era arsip 2008--2017 (IC40 s.d. IC86c) | **Sebelum lihat data** |
| 18/11/2026 | Rentang durasi jendela waktu ($\Delta t$) | $10 \text{ s.d. } 300 \text{ hari}$ | Menjangkau karakteristik flaring periodik blazar AGN | **Sebelum lihat data** |
| 18/11/2026 | Jumlah simulasi pengacakan (*pseudo-exp*) | $M = 1000$ iterasi | Memenuhi batas presisi empiris signifikansi statistik | **Sebelum lihat data** |
| 18/11/2026 | Skema pengacakan waktu | *In-season scrambling* | Mempertahankan ketidaksamaan livetime & laju detektor | **Sebelum lihat data** |
