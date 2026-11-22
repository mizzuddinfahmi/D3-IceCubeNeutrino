import numpy as np
import healpy as hp
import matplotlib as mpl
import matplotlib.pyplot as plt

# Useful plotting settings
mpl.rcParams['font.family']='serif'
mpl.rcParams['text.usetex']=True
mpl.rcParams['font.size']=17

# Read the negative log10 of the pvalues from input file
logpVal = np.genfromtxt("../resources/Fig1_Skymap/logpVal_skymap.txt", skip_header=1).T[2]

# Plot!
hp.projview(logpVal, rot=(180,0,0),
            coord=["G"], graticule=True,
            unit="$-\log_{10}(p_{\mathrm{local}})$",
            cb_orientation="horizontal", projection_type='hammer', 
            min=0, max=7, cmap='bone_r', flip='astro',
            longitude_grid_spacing=45, latitude_grid_spacing=30,
            graticule_color='silver',
            fontsize={'cbar_label':20, 'cbar_tick_label':16, 'xtick_label':16, 'ytick_label':16},
            show_tickmarkers=True, cbar_ticks=[1,3,5,7],
            override_plot_properties={'cbar_label_pad': 5, 'cbar_pad': 0.15, "cbar_tick_direction": "out"},
            xtick_label_color="k", margins=()
           )
ax = plt.gca()
ax.set_yticklabels([r"$-60^{\circ}$", r"$-30^{\circ}$", "", r"$+30^{\circ}$", r"$+60^{\circ}$"], fontsize=16)
ax.text(1.01, 0.43, "0h", horizontalalignment="left", verticalalignment="center",
        transform=ax.transAxes, fontsize=16
       )
ax.text(-0.053, 0.43, "24h", horizontalalignment="left", verticalalignment="center",
        transform=ax.transAxes, fontsize=16
       )
ax.text(0.5, 0.43, "12h", horizontalalignment="center", verticalalignment="center",
        transform=ax.transAxes, fontsize=16
       )

# Add best 3 sources
x, y = np.radians(180-4.0667e+01), np.radians(-6.9e-03)
ax.scatter(x, y, marker="o", s=100,
           facecolors='none', edgecolors="k")
ax.text(x+np.radians(5),y+np.radians(7), r"NGC\,1068",
        horizontalalignment='center',
        verticalalignment='center')
x, y = np.radians(180-216.76), np.radians(23.80)
ax.scatter(x, y, marker="o", s=100,
           facecolors='none', edgecolors="k")
ax.text(x,y+np.radians(10), r"PKS\,1424+240",
        horizontalalignment='center',
        verticalalignment='center')
x, y = np.radians(180-77.36), np.radians(5.70)
ax.scatter(x, y, marker="o", s=100,
           facecolors='none', edgecolors="k")
ax.text(x-np.radians(30),y+np.radians(9), r"TXS\,0506+056",
        horizontalalignment='center',
        verticalalignment='center')

ax.set_xlabel("Right Ascension [deg]", labelpad=15, fontsize=18)
ax.set_ylabel("Declination [deg]", labelpad=35, fontsize=18)

# Save figure
plt.savefig("plots/skymap.png",
            dpi=800, bbox_inches='tight', pad_inches=0.05)
