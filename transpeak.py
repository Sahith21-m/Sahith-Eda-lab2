import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the dataset
file_path = r'Electrical Data\MOSFET_ID_VDS.csv'
dft = pd.read_csv(file_path)   # columns: V_DS (V), V_GS (V), I_D (mA)

# 2. Create subplots
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Variables to store the single highest overall peak
max_gm_overall = -np.inf
max_vgs_overall = None
target_vds = None

# 3. Plot all curves
for v_ds, g in dft.groupby('V_DS (V)'):
    g = g.sort_values('V_GS (V)')  # Always sort the sweep axis
    
    v_gs = g['V_GS (V)'].values
    i_d = g['I_D (mA)'].values
    gm = np.gradient(i_d, v_gs)

    # Plot I_D vs V_GS on left panel
    ax[0].plot(v_gs, i_d, linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

    # Plot gm vs V_GS on right panel
    ax[1].plot(v_gs, gm, linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

    # Find local peak for this curve
    idx_peak = np.argmax(gm)
    
    # Track the highest peak overall (e.g., at highest V_DS or V_DS = 5V)
    if gm[idx_peak] > max_gm_overall:
        max_gm_overall = gm[idx_peak]
        max_vgs_overall = v_gs[idx_peak]
        target_vds = v_ds

# 4. Mark ONLY the single overall maximum peak on the right plot
ax[1].plot(max_vgs_overall, max_gm_overall, 'ro', markersize=7)  # Single red dot

ax[1].annotate(
    f'Max Peak: {max_gm_overall:.2f} mS\n@ $V_{{GS}}$ = {max_vgs_overall:.2f} V ($V_{{DS}}$={target_vds}V)',
    xy=(max_vgs_overall, max_gm_overall),
    xytext=(max_vgs_overall + 0.15, max_gm_overall * 0.85),
    arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2),
    fontsize=9,
    bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.4)
)

print(f"Overall Peak gm: {max_gm_overall:.4f} mS at V_GS = {max_vgs_overall:.2f} V (V_DS = {target_vds} V)")

# Formatting
ax[0].set_title('Transfer Characteristics ($I_D$ vs $V_{GS}$)', fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)')
ax[0].set_ylabel('$I_D$ (mA)')

ax[1].set_title('Transconductance ($g_m = dI_D/dV_{GS}$)', fontweight='bold')
ax[1].set_xlabel('$V_{GS}$ (V)')
ax[1].set_ylabel('$g_m$ (mS)')

for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)

plt.tight_layout()
plt.savefig('gm_transfer_single_peak.png', dpi=300)
plt.show()