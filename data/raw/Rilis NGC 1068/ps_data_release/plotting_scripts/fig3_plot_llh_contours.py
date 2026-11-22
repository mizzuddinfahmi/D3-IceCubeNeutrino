import numpy as np
from scipy.stats import chi2
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.colors as mc
import colorsys

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=16

# A function to make the blue colormap a bit lighter.
# Taken from: https://scipy-cookbook.readthedocs.io/items/Matplotlib_ColormapTransformations.html
def cmap_map(function, cmap):
    """ Applies function (which should operate on vectors of shape 3: [r, g, b]), on colormap cmap.
    This routine will break any discontinuous points in a colormap.
    """
    cdict = cmap._segmentdata
    step_dict = {}
    # Firt get the list of points where the segments start or end
    for key in ('red', 'green', 'blue'):
        step_dict[key] = list(map(lambda x: x[0], cdict[key]))
    step_list = sum(step_dict.values(), [])
    step_list = np.array(list(set(step_list)))
    # Then compute the LUT, and apply the function to the LUT
    reduced_cmap = lambda step : np.array(cmap(step)[0:3])
    old_LUT = np.array(list(map(reduced_cmap, step_list)))
    new_LUT = np.array(list(map(function, old_LUT)))
    # Now try to make a minimal segment definition of the new LUT
    cdict = {}
    for i, key in enumerate(['red','green','blue']):
        this_cdict = {}
        for j, step in enumerate(step_list):
            if step in step_dict[key]:
                this_cdict[step] = new_LUT[j, i]
            elif new_LUT[j,i] != old_LUT[j, i]:
                this_cdict[step] = new_LUT[j, i]
        colorvector = list(map(lambda x: x + (x[1], ), this_cdict.items()))
        colorvector.sort()
        cdict[key] = colorvector

    return mpl.colors.LinearSegmentedColormap('colormap',cdict,1024)

light_blues = cmap_map(lambda x: x/2 + 0.5, mpl.cm.Blues_r)

# Best fit point in (gamma, flux_normalization)
best_fit = (3.2, 5.0)

# Number of bins used to generate the histograms
nbins = 300

# Read histogram information from input file
x,y,z = np.genfromtxt('../resources/Fig3_Profile_Llh/llh_contour_2D.txt', skip_header=1).T
gamma = x.reshape(nbins,nbins)
phi0 = y.reshape(nbins,nbins)
histo = z.reshape(nbins,nbins)

(phi01D,
 ts_1D_phi0,
 gamma1D,
 ts_1D_gamma) = np.genfromtxt('../resources/Fig3_Profile_Llh/llh_contour_1D.txt', skip_header=1).T

# Plot!
fig = plt.figure(figsize=(5,4.5))
ax = fig.add_axes((.0, .0, .67, .67))
ax2 = fig.add_axes((0.7, .0, 0.25, .67))
ax3 = fig.add_axes((.0, .7, 0.67, .25))
ax4 = fig.add_axes((.97, 0.0, 0.03, 0.67))

cbar = ax.contourf(gamma, phi0, histo,
                  levels=np.linspace(0, 16, 1000),
                  cmap=light_blues, vmin=0, vmax=16)
# 68% and 95% confidence intervals calculated using Wilks' theorem 
# with 2 degrees of freedom.
confidence_intervals_2D = (chi2.isf(0.32, 2), chi2.isf(0.05, 2))
contour = ax.contour(gamma, phi0, histo,
                     levels=confidence_intervals_2D,
                     colors=['k','k'],
                     linestyles=['-', '--'])
plt.clabel(contour, fmt={confidence_intervals_2D[0]: r'68\%',
                         confidence_intervals_2D[1]: r'95\%'},
           inline=1, fontsize=15, inline_spacing=0)

# Plot the best fit point.

ax.scatter(best_fit[0], best_fit[1],
        color='k', marker='+', s=50,
        label='Best-Fit')

# Plot the profile likelihoods.
ax2.plot(ts_1D_phi0, phi01D, color='k')
# 68% confidence interval calculated using Wilks' theorem 
# with 1 degree1 of freedom.
confidence_interval_1D = chi2.isf(0.32, 1)
idxs = np.where(ts_1D_phi0 < confidence_interval_1D)[0]
ax2.axhspan(phi01D[idxs[0]],
            phi01D[idxs[-1]],
            color='grey', alpha=0.2)
ax3.plot(gamma1D, ts_1D_gamma, color='k')
idxs = np.where(ts_1D_gamma < confidence_interval_1D)[0]
ax3.axvspan(gamma1D[idxs[0]],
            gamma1D[idxs[-1]],
            color='grey', alpha=0.2)

# Colorbar stuff
cb = fig.colorbar(cbar, cax=ax4, orientation="vertical")
cb.ax.xaxis.set_ticks_position('top')
cb.ax.xaxis.set_label_position('top')
cb.set_ticks([0., 2.5, 5., 7.5, 10., 12.5, 15.])
cb.set_label(label=r'$-2 \times \Delta \log \mathcal{L}$', labelpad=10)
ax4.tick_params(axis='x', which='major', pad=2)

# Other adjustments
ax.set_ylim(0.7, 11)
ax.set_xlim(2.3, 4.0)
ax.set_xticks([2.5, 3.0, 3.5])
ax.set_xlabel(r'Spectral Index $\gamma$')
ax.set_ylabel(r'$\Phi^{1\,\mathrm{TeV}}_{\nu_{\mu}+\bar{\nu}_{\mu}}$ [$10^{-11}$ TeV$^{-1}$ cm$^{-2}$ s$^{-1}$]')

ax3.set_xlim(ax.get_xlim())
ax3.set_xticklabels([])
ax3.set_ylim(0, 4)
ax3.set_ylabel(r'$-2 \times \Delta \log \mathcal{L}$')

ax2.set_ylim(ax.get_ylim())
ax2.set_yticklabels([])
ax2.set_xlim(0, 4)
ax2.set_xlabel(r'$-2 \times \Delta \log \mathcal{L}$')

# Add a legend
ax.legend(loc='lower left', bbox_to_anchor=(-.05,.8), frameon=False, handletextpad=0.1)

# Save figure
fig.savefig("./plots/llh_contours.png", dpi=500, bbox_inches='tight')
