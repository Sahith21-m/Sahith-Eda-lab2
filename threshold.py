import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load the dataset
file_path = r'Electrical Data\MOSFET_ID_VGS.csv'
dft = pd.read_csv(file_path)   # columns: V_GS (V), V_DS (V), I_D (mA)

# 2. Create subplots
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

# Variables to track peak gm and corresponding sweep data
max_gm_overall = -np.inf
max_vgs_overall = None
target_vds = None
best_group_data = None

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
    
    # Track overall maximum peak curve
    if gm[idx_peak] > max_gm_overall:
        max_gm_overall = gm[idx_peak]
        max_vgs_overall = v_gs[idx_peak]
        target_vds = v_ds
        best_group_data = (v_gs, i_d, idx_peak)

# 4. Estimate VT using np.polyfit around maximum gm
v_gs_best, i_d_best, idx_peak_best = best_group_data

# Window of points around peak gm for linear fit
fit_window = 2  # 2 points on either side of the peak index
start_idx = max(0, idx_peak_best - fit_window)
end_idx = min(len(v_gs_best), idx_peak_best + fit_window + 1)

v_gs_fit = v_gs_best[start_idx:end_idx]
i_d_fit = i_d_best[start_idx:end_idx]

# Linearly fit I_D = p[0]*V_GS + p[1]
# p[0] is slope (m), p[1] is y-intercept (c)
p = np.polyfit(v_gs_fit, i_d_fit, deg=1)
m, c = p[0], p[1]

# Calculate x-intercept where I_D = 0
v_t = -c / m

print(f"Overall Peak gm: {max_gm_overall:.4f} mS at V_GS = {max_vgs_overall:.2f} V (V_DS = {target_vds} V)")
print(f"Linear Fit Equation: I_D = {m:.4f} * V_GS + ({c:.4f})")
print(f"Estimated Threshold Voltage (V_T): {v_t:.4f} V")

# 5. Plot extrapolation line and V_T point on ax[0]
v_gs_extrap = np.linspace(v_t, max_vgs_overall, 50)
i_d_extrap = m * v_gs_extrap + c

ax[0].plot(v_gs_extrap, i_d_extrap, 'k--', linewidth=1.5, label=f'Tangent Fit ($V_T$ = {v_t:.2f} V)')
ax[0].plot(v_t, 0, 'ro', markersize=7)  # Red dot at I_D = 0, V_GS = V_T
ax[0].annotate(
    f'$V_T = {v_t:.2f}$ V',
    xy=(v_t, 0),
    xytext=(v_t + 0.2, max(i_d_best) * 0.15),
    arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2),
    fontsize=9,
    bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgreen', alpha=0.5)
)

# 6. Mark single overall maximum peak on ax[1]
ax[1].plot(max_vgs_overall, max_gm_overall, 'ro', markersize=7)
ax[1].annotate(
    f'Max Peak: {max_gm_overall:.2f} mS\n@ $V_{{GS}}$ = {max_vgs_overall:.2f} V ($V_{{DS}}$={target_vds}V)',
    xy=(max_vgs_overall, max_gm_overall),
    xytext=(max_vgs_overall + 0.15, max_gm_overall * 0.85),
    arrowprops=dict(facecolor='black', arrowstyle='->', lw=1.2),
    fontsize=9,
    bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.4)
)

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
plt.savefig('gm_transfer_vt_extrapolation.png', dpi=350)
plt.show()