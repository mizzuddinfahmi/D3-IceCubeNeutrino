"""
src/parse_icecat_table3.py
Mengekstrak Tabel 3 jurnal ICECAT-1 (Abbasi et al., ApJS 269, 25, 2023; arXiv:2304.01174)
dari PDF acuan di doc/reference/ ke results/tables/icecat_paper_table3.csv.

Dijalankan SEKALI (butuh `pdftotext` dari poppler). Notebook 08 hanya membaca CSV hasilnya,
sehingga replikator tidak perlu poppler. Jalankan dari akar proyek:
    python src/parse_icecat_table3.py
"""
import re
import subprocess
from pathlib import Path

import pandas as pd

PDF = next(Path("doc/reference").glob("03_IceCube_ICECAT-1_*.pdf"))
OUT = Path("results/tables/icecat_paper_table3.csv")

txt = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
txt = txt.replace("\u2212", "-")

start = txt.index("Table 3. Alert events in the catalog")
body = txt[start:]
hdr = re.compile(r"(IC\d{6}[A-Z]?)(\*?)\s+(\d{5}\.\d+)\s+([\d.]+)\+[\d.]+")
matches = list(hdr.finditer(body))

rows = []
for i, m in enumerate(matches):
    end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
    block = body[m.start():end]
    ra = float(m.group(4))
    # baris dec: "<ra_minus> <dec>+<dec_plus>" lalu "-<dec_minus> <E> <S> <sumber>"
    mdec = re.search(r"(-?[\d.]+)\+[\d.]+\s*\n\s*-[\d.]+\s+(\d+)\s+(\d\.\d\d)\s+(.*)", block)
    if not mdec:
        mdec = re.search(r"\n\s*-?[\d.]*\s+(-?[\d.]+)\+[\d.]+\s*\n\s*-[\d.]+\s+(\d+)\s+(\d\.\d\d)\s+(.*)", block)
    if not mdec:
        continue
    dec = float(mdec.group(1))
    energy = int(mdec.group(2))
    sig = float(mdec.group(3))
    src = mdec.group(4).strip().split("\n")[0].strip()
    msrc = re.match(r"(.+?)\s*\(([\d.]+)\)", src)
    name_src, dist = (msrc.group(1).strip(), float(msrc.group(2))) if msrc and "..." not in src else ("", float("nan"))
    rows.append(dict(NAME=m.group(1), CR_VETO_STAR=bool(m.group(2)), MJD=float(m.group(3)), RA=ra, DEC=dec,
                     ENERGY=energy, SIGNAL=sig, NEAREST_SOURCE=name_src, NEAREST_DIST_DEG=dist))

df = pd.DataFrame(rows).drop_duplicates("NAME")
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"{len(df)} alert terparsing -> {OUT}")
