import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=12



# Load all data for the spectra.

# Load NGC 1068 spectrum
(ngc_E_bins,
 ngc_best_fit,
 ngc_low_68,
 ngc_up_68) = np.genfromtxt('../resources/Fig5_Flux_Comparison/ngc1068_spectrum_68.txt', skip_header=1).T

# Load TXS 0506+056 spectrum
(txs_E_bins,
 txs_best_fit,
 txs_low_68,
 txs_up_68) = np.genfromtxt('../resources/Fig5_Flux_Comparison/txs0506+056_spectrum_68.txt', skip_header=1).T

# Diffuse flux from numu
(tracks_E_bins,
 tracks_flux_low,
 tracks_flux_up) = np.genfromtxt('../resources/Fig5_Flux_Comparison/diffuse_numu_spectrum.txt', skip_header=1).T

# Diffuse from nue nutau
(cascades_E_bins,
 cascades_flux,
 cascades_xerr_low,
 cascades_xerr_up,
 cascades_yerr_low,
 cascades_yerr_up,
 cascades_upper_lim) = np.genfromtxt('../resources/Fig5_Flux_Comparison/diffuse_nue_nutau_spectrum.txt', skip_header=1).T


# Plot!
fig, ax = plt.subplots(figsize=(5,3.))

# NGC 1068 spectrum
ngc_color='#343E78'
ax.plot(ngc_E_bins, ngc_low_68, color=ngc_color, linestyle='--')
ax.plot(ngc_E_bins, ngc_up_68, color=ngc_color, linestyle='--')
ax.plot(ngc_E_bins, ngc_best_fit, color=ngc_color, linestyle='-')
ax.fill_between(ngc_E_bins, ngc_low_68, ngc_up_68, color=ngc_color,
                alpha=0.5, label=r'NGC\,1068')

# TXS 0506+056 spectrum
txs_color='#E37222'
ax.plot(txs_E_bins, txs_low_68, color=txs_color, linestyle='--')
ax.plot(txs_E_bins, txs_up_68, color=txs_color, linestyle='--')
ax.plot(txs_E_bins, txs_best_fit, color=txs_color, linestyle='-')
ax.fill_between(txs_E_bins, txs_low_68, txs_up_68, color=txs_color,
                alpha=0.5, label=r'TXS\,0506+056')

# Diffuse flux from numu
ax.fill_between(tracks_E_bins, tracks_flux_low, tracks_flux_up,
                alpha=0.5, color='#CCCCC6', label=r'Diffuse flux from $\nu_{\mu}$(25)')

# Diffuse flux from nue nutau
mask = cascades_flux != 0
ax.errorbar(cascades_E_bins[mask], cascades_flux[mask],
            xerr=[cascades_xerr_low[mask],cascades_xerr_up[mask]],
            yerr=[cascades_yerr_low[mask], cascades_yerr_up[mask]],
            color='#800000', fmt='o', markersize=3, ls='',
            label=r'Diffuse flux from $\nu_{e}\nu_{\tau}$(17)')
# Diffuse flux from nue nutau upper limits
ax.errorbar(cascades_E_bins[~mask], cascades_upper_lim[~mask],
            xerr=[cascades_xerr_low[~mask],cascades_xerr_up[~mask]],
            yerr=cascades_upper_lim[~mask]/2,
            color='#800000', ls='', uplims=True)

# Axes settings
ax.set_yscale('log')
ax.set_xscale('log')
ax.set_ylim(9e-15, 1.5e-9)
ax.set_xlim(1e3, 10**(7))
ax.tick_params(axis='both', which='major', pad=10)
ax.set_ylabel(r'$E^2_{\nu} \mathit{\Phi}_{\nu + \bar{\nu}}$ [TeV cm$^{-2}$ s$^{-1}$]', labelpad=10)
ax.set_xlabel(r'$E_{\nu}$ [GeV]', labelpad=10)

# Add legend
ax.legend(loc='lower left', frameon=False, handletextpad=0.4,
          bbox_to_anchor=(-0.037, 1.01), ncol=2, columnspacing=1.2)

# Save figure
fig.savefig("./plots/contribution_to_diffuse_flux.pdf", bbox_inches='tight')
