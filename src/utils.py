"""
src/utils.py
Fungsi bantu yang dipakai ulang di banyak notebook.
Semua fungsi sudah didokumentasi — jangan hapus docstring.
"""

import numpy as np


# ============================================================
# KOORDINAT
# ============================================================

def angular_distance_deg(ra1, dec1, ra2, dec2):
    """
    Hitung jarak sudut (derajat) antara dua posisi ekuatorial.

    Parameters
    ----------
    ra1, dec1 : float atau array-like, derajat
        Posisi event.
    ra2, dec2 : float
        Posisi sumber target.

    Returns
    -------
    psi_deg : float atau np.ndarray
        Jarak sudut dalam derajat.
    """
    ra1, dec1, ra2, dec2 = map(np.deg2rad, [ra1, dec1, ra2, dec2])
    cos_psi = (np.sin(dec1) * np.sin(dec2) +
               np.cos(dec1) * np.cos(dec2) * np.cos(ra1 - ra2))
    return np.rad2deg(np.arccos(np.clip(cos_psi, -1, 1)))


# Alias kompatibilitas dengan nama singkat Panduan Bab 8.4 dan NB 00
angsep = angular_distance_deg


# ============================================================
# LATAR BELAKANG
# ============================================================

def background_pdf_sindec(sin_dec, bins=100):
    """
    Estimasi kerapatan latar B(delta) dari histogram sin(dec).

    B(delta) = h(sin delta) / (2 pi)

    Parameters
    ----------
    sin_dec : array-like
        Nilai sin(deklinasi) semua event.
    bins : int
        Jumlah bin histogram.

    Returns
    -------
    centers : np.ndarray
        Pusat bin dalam sin(dec).
    B : np.ndarray
        Kerapatan latar per steradian di tiap bin.
    """
    counts, edges = np.histogram(sin_dec, bins=bins, range=(-1, 1), density=True)
    centers = 0.5 * (edges[:-1] + edges[1:])
    return centers, counts / (2 * np.pi)


# ============================================================
# SIGNAL PDF
# ============================================================

def signal_pdf(psi_rad, sigma_rad):
    """
    PDF sinyal Gaussian 2D (Persamaan 15 panduan).

    Parameters
    ----------
    psi_rad : float atau array-like
        Jarak sudut event ke sumber (radian).
    sigma_rad : float atau array-like
        Galat sudut rekonstruksi (radian).

    Returns
    -------
    S : np.ndarray
        PDF sinyal per steradian.
    """
    return (1.0 / (2 * np.pi * sigma_rad**2)) * np.exp(-psi_rad**2 / (2 * sigma_rad**2))


# ============================================================
# LIKELIHOOD & TEST STATISTIC
# ============================================================

def log_likelihood(ns, N, S, B):
    """
    Log-likelihood (Persamaan 14 panduan).

    Parameters
    ----------
    ns : float
        Jumlah event sinyal (parameter, >= 0).
    N : int
        Total jumlah event.
    S : array-like
        PDF sinyal tiap event.
    B : array-like
        PDF latar tiap event.

    Returns
    -------
    logL : float
    """
    ns = max(float(ns), 0.0)
    return float(np.sum(np.log(ns / N * np.asarray(S) + (1 - ns / N) * np.asarray(B))))


def compute_TS(N, S, B):
    """
    Hitung Test Statistic (Persamaan 17 panduan).

    Returns
    -------
    TS : float
    ns_hat : float
        Estimasi jumlah sinyal maksimum likelihood.
    """
    from scipy.optimize import minimize_scalar
    logL0 = log_likelihood(0, N, S, B)
    result = minimize_scalar(
        lambda ns: -log_likelihood(ns, N, S, B),
        bounds=(0, N), method='bounded'
    )
    ns_hat = result.x
    logL_hat = -result.fun
    TS = 2 * (logL_hat - logL0)
    return float(TS), float(ns_hat)


# ============================================================
# SCRAMBLING
# ============================================================

def scramble_ra(df, rng):
    """
    Acak Right Ascension secara seragam di [0, 360).
    Kolom lain (dec, energi, galat sudut) tidak diubah.

    Parameters
    ----------
    df : pd.DataFrame
    rng : np.random.Generator

    Returns
    -------
    df_scr : pd.DataFrame — salinan baru, bukan in-place.
    """
    df_scr = df.copy()
    df_scr['ra'] = rng.uniform(0, 360, size=len(df))
    return df_scr


# ============================================================
# P-VALUE & SIGNIFIKANSI
# ============================================================

def compute_pvalue(TS_null, TS_obs):
    """
    Hitung p-value (konvensi konservatif, Persamaan 19 panduan).

    p = (k + 1) / (M + 1)  dengan k = jumlah pseudo-exp. dengan TS >= TS_obs.
    """
    k = int(np.sum(np.asarray(TS_null) >= TS_obs))
    M = len(TS_null)
    return (k + 1) / (M + 1)


def pvalue_to_sigma(p):
    """
    Konversi p-value ke signifikansi satu sisi (sigma).

    Contoh: p=2.87e-7 → ~5 sigma.
    """
    from scipy.stats import norm
    return float(norm.isf(p))

