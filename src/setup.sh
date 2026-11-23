#!/usr/bin/env bash
# setup.sh — jalankan sekali untuk menyiapkan environment
# Gunakan: bash setup.sh

set -e   # hentikan jika ada error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "======================================"
echo "  Setup Environment IceCube UAS"
echo "======================================"

# 1. Buat virtual environment jika belum ada
if [ ! -d ".venv" ]; then
    echo "[1/4] Membuat virtual environment..."
    python3 -m venv .venv
else
    echo "[1/4] Virtual environment sudah ada, skip."
fi

# 2. Aktifkan dan install paket
echo "[2/4] Menginstall paket dari requirements.txt..."
source .venv/bin/activate
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

# 3. Daftarkan sebagai Jupyter kernel
echo "[3/4] Mendaftarkan kernel 'IceCube-UAS' ke Jupyter..."
python -m ipykernel install --user \
    --name icecube-uas \
    --display-name "IceCube-UAS (Python 3.12)"

# 4. Verifikasi
echo "[4/4] Verifikasi instalasi..."
python -c "
import numpy, scipy, pandas, astropy, matplotlib, ipykernel
print('  numpy      :', numpy.__version__)
print('  scipy      :', scipy.__version__)
print('  pandas     :', pandas.__version__)
print('  astropy    :', astropy.__version__)
print('  matplotlib :', matplotlib.__version__)
print('  ipykernel  :', ipykernel.__version__)
"

echo ""
echo "======================================"
echo "  SELESAI. Buka VSCode, pilih kernel:"
echo "  'IceCube-UAS (Python 3.12)'"
echo "======================================"

