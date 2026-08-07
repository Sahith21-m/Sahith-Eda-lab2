# =====================================================================
# EC2L104 - Introduction to EDA Tools
# Reads a CSV file of MOSFET output characteristics exported from the
# simulator, plots I_D vs V_DS for every gate voltage, and then plots
# the differential output conductance g_d = dI_D/dV_DS.
# =====================================================================
import pandas as pd  # tables: reads the CSV file
import matplotlib.pyplot as plt  # plotting
import numpy as np  # arrays and the numerical derivative

#
# 1. Load the CSV file
# The leading r makes this a "raw string" so that the backslashes in a
# Windows path are not treated as escape characters.
# Better still: keep the file next to this script and write
# file_path = 'mosfet_output.csv'
#
file_path = r'Electrical Data\MOSFET_ID_VDS.csv'

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)  # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

#
# 2. Open the first plotting window (10 x 6 inches)
#
plt.figure(1, figsize=(10, 6))

#
# 3. groupby splits the table into one sub-table per unique V_GS value,
# so each pass of the loop draws one curve of the family.
# v_gs -> the gate voltage of this group (a number)
# group -> a small DataFrame holding only that group's rows
#
for v_gs, group in df.groupby('V_GS (V)'):
    plt.plot(
        group['V_DS (V)'],  # x data
        group['I_D (mA)'],  # y data
        marker='o',  # a dot at every measured point
        linewidth=2,  # thicker line
        label=f'$V_{{GS}}$ = {v_gs} V'  # legend entry; {{ }} escapes a brace
    )

#
# 4. Labels, title, legend, grid. Text between $ signs is typeset as maths.
#
plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', title_fontsize=11,
           loc='upper left', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()  # stop labels being clipped
plt.savefig('id_vds.png', dpi=300)  # save BEFORE plt.show()

#
# 5. A second, separate window for the derivative
# np.gradient(y, x) returns dy/dx with the same length as y.
# Units here: mA / V = mS.
#
plt.figure(2, figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):
    v_ds = group['V_DS (V)']
    i_d = group['I_D (mA)']

    did_dvds = np.gradient(i_d, v_ds)  # numerical derivative

    plt.plot(
        v_ds,
        did_dvds,
        marker='s',
        linestyle='--',
        linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V'
    )

plt.title('MOSFET Differential Output Conductance ($g_d = dI_D/dV_{DS}$)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS or mA/V)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('gd_vds.png', dpi=300)

#
# 6. Display every figure that was created. One call, at the very end.
#
plt.show()