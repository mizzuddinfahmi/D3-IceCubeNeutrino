# Script to assemble Panduan_Proyek_Neutrino_IceCube_4Minggu.md cleanly
import re

with open("/home/azzam/Documents/ATMOL Partikel Kom Material/partikel/uas/panduan_raw.txt") as f:
    raw = f.read()

pages = raw.split("\x0c")
print(f"Total raw pages: {len(pages)}")
