import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=14
signal_color = '#0065BD'
background_color = '#E37222'
sum_color = '#808080'

# Read from input file
(bins,
 bin_centers,
 signal_prediction,
 background_prediction,
 counts_exp) = np.genfromtxt('../resources/Fig2_Finescan/psi_square.txt', skip_header=1).T
# Compute poissonian error on experimental counts
errs_exp = np.sqrt(counts_exp)

# Plot!
fig, ax = plt.subplots(figsize=(4,3.5))

ax.hist(bin_centers, bins=bins,
        weights=signal_prediction,
        color=signal_color, histtype='step',
        lw=2, label='Signal', zorder=99)
ax.hist(bin_centers, bins=bins, weights=signal_prediction,
        color=signal_color, histtype='stepfilled',
        lw=2, zorder=99, alpha=0.4)
ax.hist(bin_centers, bins=bins,
        weights=background_prediction,
        color=background_color, histtype='step',
        lw=2, label='Background')
ax.hist(bin_centers, bins=bins,
        weights=background_prediction,
        color=background_color, histtype='stepfilled',
        lw=2, alpha=0.15)
ax.hist(bin_centers, bins=bins,
        weights=background_prediction+signal_prediction,
        color=sum_color, histtype='step',
        lw=2, label='Total')
ax.errorbar(bin_centers, counts_exp, yerr=errs_exp,
            label='Data', linewidth=0, elinewidth=1.5,
            color='black', fmt='.', markersize=10, zorder=100)

ax.set_ylabel(r"Events")
ax.set_xlabel(r"$\hat{\psi}^2$ [deg$^2$]")

ax.legend(loc='lower left', frameon=False, ncol=2,
          bbox_to_anchor=(-0.03, 1.0))

ax.set_xlim([0.0, bins[-1]])
ax.set_yticks([20 * i + 20 for i in range(6)])
ax.set_ylim([0.0, 90])

# Save figure.
fig.savefig("./plots/psi_square.pdf", bbox_inches='tight')
