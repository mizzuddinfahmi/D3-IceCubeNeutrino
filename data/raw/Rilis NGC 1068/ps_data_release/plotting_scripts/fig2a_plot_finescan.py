import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1 import make_axes_locatable
from matplotlib.lines import Line2D

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=14
mpl.rcParams['xtick.major.pad']=10
mpl.rcParams['ytick.major.pad']=10

# NGC1068 coordinates from our source candidates list,
# its apparent size r, the contour levels, and the log10(p-value).
ra_ngc1068, dec_ngc1068, r_ngc_1068 = 4.0667e+01, -6.9e-03, 0.055
levels = (2.61439763, 6.64916465)
maximum_logpVal = 7.1

# Number of bins used to generate the histograms, the
# minimum and maximum R.A. and Dec. and the bins for
# the plot.
nbins=300
min_ra, max_ra = 39.6, 41.6
min_dec, max_dec = -1.0, 1.0
edges_x = np.linspace(min_ra, max_ra, nbins + 1)
edges_y = np.linspace(min_dec, max_dec, nbins + 1)

# Read histogram information from input file
x,y,w,z = np.genfromtxt('../resources/Fig2_Finescan/hotspot_finescan.txt', skip_header=True).T

# And reshape to 2-dimensional array we can use for plotting
right_ascension = x.reshape(nbins,nbins)
declination = y.reshape(nbins,nbins)
logpVal_histo = w.reshape(nbins,nbins)
ts_histo = z.reshape(nbins,nbins)

# Plot!
fig = plt.figure(figsize=(3, 3))
ax = fig.add_axes((.0, .0, 0.78, .86))

# Plot the pvalue map and the contours
cbar = ax.contourf(right_ascension, declination, logpVal_histo.T,
                   bins=[edges_x, edges_y], cmap='viridis_r',
                   levels=500,  vmax=maximum_logpVal)
CS = ax.contour(right_ascension, declination, -(ts_histo.T-np.max(ts_histo.T)),
                levels=levels, colors=['w', 'w'],
                linestyles=['-', '--'], zorder=5)
plt.clabel(CS, fmt={levels[0]: r'68\%',
                    levels[1]: r'95\%'},
           inline=1, fontsize=10, inline_spacing=-4)

# Plot the best fit point
max_ind = np.where(logpVal_histo.T == np.max(logpVal_histo.T))
max_ind_ts = np.where(ts_histo.T == np.max(ts_histo.T))
ax.scatter(right_ascension[max_ind], declination[max_ind],
           marker="+", s=30, color='w', label='$\\nu_{\\mu}$\,Best-Fit')

# Plot NGC1068 with its apparent size
ax.scatter(ra_ngc1068, dec_ngc1068, marker=".", s=5, color='red')
circle = plt.Circle((ra_ngc1068,dec_ngc1068), r_ngc_1068, color='red',
            linewidth=1, fill=False)
ax.add_artist(circle)
red_circle = Line2D([ra_ngc1068], [dec_ngc1068], marker=r'$\odot$', color='r',
                markersize=7, ls='')
handles, labels = ax.get_legend_handles_labels()
handles.append(red_circle)
labels.append(r'NGC\,1068')

ax.set_xlabel(r'Right Ascension [deg]', labelpad=10)
ax.set_ylabel(r'Declination [deg]')
ax.set_ylim(-0.4, 0.6)
ax.set_xlim(40.2, 41.2)
ax.set_xticks(np.linspace(40.2, 41.2, 6))

ax.set_aspect('equal')
ax.invert_xaxis()

# Colorbar stuff
divider = make_axes_locatable(ax)
cax = divider.new_vertical(size='7%', pad=0.13)
fig.add_axes(cax)
plt_cbar = fig.colorbar(cbar, orientation="horizontal", cax=cax)
plt_cbar.ax.xaxis.set_ticks_position('top')
plt_cbar.ax.xaxis.set_label_position('top')
plt_cbar.set_ticks([1, 3, 5, 7])
plt_cbar.ax.xaxis.set_tick_params(pad=3)
plt_cbar.set_label(r"$-\log_{10}(p_{\mathrm{local}})$", labelpad=6)

# Add legend
ax.legend(handles, labels, loc='upper center',
          bbox_to_anchor=(0.47, 1.01),frameon=False,
          handletextpad=-0.4, ncol=2, columnspacing=.1)

# Save figure
fig.savefig("./plots/hotspot_finescan.png", dpi=500, bbox_inches='tight')
