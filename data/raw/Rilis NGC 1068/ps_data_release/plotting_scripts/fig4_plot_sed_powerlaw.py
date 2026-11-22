import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=13


# Load all data for the SED.

# Load NGC 1068 spectrum
(E_bins,
 best_fit,
 low_95,
 up_95) = np.genfromtxt('../resources/Fig4_SED/ngc1068_spectrum_95.txt', skip_header=1).T

# Load neutrino model from
# Inoue et al. (ApJL 880, 40 (2019))
# and Inoue et al. (ApJL 891, L33 (2020))
(model_inoue_bins,
 model_inoue_low,
 model_inoue_up) = np.genfromtxt('../resources/Fig4_SED/model_inoue_et_al.txt', skip_header=True).T

# Load neutrino model from Murase et al. (PRL 125, 011101 (2020))
(model_murase_bins,
 model_murase_flux) = np.genfromtxt('../resources/Fig4_SED/model_murase_et_al.txt', skip_header=True).T

# Load electromagnetic observations
(em_E_bins,
 em_flux,
 em_err_low,
 em_err_up) = np.genfromtxt('../resources/Fig4_SED/electromagnetic_observations.txt', skip_header=True).T

# Load 0.1 to 100 GeV gamma-ray data from Fermi
(Efgl_E_bins,
 Efgl_flux,
 Efgl_xerr_low,
 Efgl_xerr_up,
 Efgl_yerr_low,
 Efgl_yerr_up,
 Efgl_UL_flag) = np.genfromtxt('../resources/Fig4_SED/gammaray_0.1_to_100_GeV.txt', skip_header=True).T

# Load >200 GeV gamma-ray upper limits from Magic
(magic_E_bins,
 magic_flux,
 magic_err_low,
 magic_err_up,
 magic_UL_flag) = np.genfromtxt('../resources/Fig4_SED/gammaray_above_200_GeV.txt', skip_header=True).T


# Plot!
fig, ax = plt.subplots(figsize=(8,4))

# NGC 1068 spectrum
ngc1068_color='#343E78'
ax.plot(E_bins, low_95, color=ngc1068_color, linestyle='--')
ax.plot(E_bins, up_95, color=ngc1068_color, linestyle='--')
ax.plot(E_bins, best_fit, color=ngc1068_color, linestyle='-')
ax.fill_between(E_bins, low_95, up_95, color=ngc1068_color,
                alpha=0.5, label=r'IceCube (this work)')

#Inoue et al Model
ax.fill_between(model_inoue_bins, model_inoue_low, model_inoue_up,
                color='#98C6EA', alpha=0.3,
                label=r'Theoretical $\nu$ model (64,65)')

# Neutrino model from Murase et al. (PRL 125, 011101 (2020))
ax.plot(model_murase_bins, model_murase_flux * 1e-3,
        color='#CCCCC6', zorder=1, linestyle='-', lw=2.0,
        label=r'Theoretical $\nu$ model (66)')

# Electromagnetic observations
ax.errorbar(em_E_bins, em_flux, yerr=[em_err_low, em_err_up],
            fmt='o', color='#686868',
            markersize=2.5, linestyle='',
            label='Electromagnetic observations (43-62)')

# 0.1 to 100 GeV gamma-ray observations
UL_mask = Efgl_UL_flag == 1
ax.errorbar(Efgl_E_bins[~UL_mask], Efgl_flux[~UL_mask],
            xerr=[Efgl_xerr_low[~UL_mask], Efgl_xerr_up[~UL_mask]],
            yerr=[Efgl_yerr_low[~UL_mask], Efgl_yerr_up[~UL_mask]],
            fmt='o', color='#33a02c',
            markersize=1.5, linestyle='',
            label='$0.1$ to $100\,\mathrm{GeV}$ gamma-rays (63)')
# 0.1 to 100 GeV gamma-ray upper limit
ax.errorbar(Efgl_E_bins[UL_mask], Efgl_flux[UL_mask],
            xerr=[Efgl_xerr_low[UL_mask], Efgl_xerr_up[UL_mask]],
            yerr=[Efgl_yerr_low[UL_mask], Efgl_yerr_up[UL_mask]],
            fmt='o', color='#33a02c', capthick=0,
            markersize=0., linestyle='', uplims=True)

# >200 GeV gamma-ray upper limits
UL_mask = magic_UL_flag == 1
ax.errorbar(magic_E_bins[UL_mask], magic_flux[UL_mask],
            xerr=[magic_err_low[UL_mask], magic_err_up[UL_mask]],
            yerr=magic_flux[UL_mask]/5,
            fmt='o', color='#b2df8a', capthick=0,
            markersize=0., linestyle='', uplims=True,
            label='$>200\,\mathrm{GeV}$ gamma-rays (42)')


# Axes settings
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_ylim(1e-14, 1.5e-9)
ax.tick_params(axis='both', which='major', pad=10)
ax.set_xlabel('Energy [GeV]', labelpad=15)
ax.set_ylabel(r'$E^{2}\mathit{\Phi}$ [TeV cm$^{-2}$ s$^{-1}$]', labelpad=15)

# Add legend
ax.legend(loc='lower left', frameon=False, handletextpad=0.5,
          bbox_to_anchor=(-0.02, 1.0), ncol=2, columnspacing=0.8)

# Save figure
fig.savefig("./plots/sed_powerlaw.pdf", bbox_inches='tight')
