import matplotlib.pyplot as plt
import pandas as pd

file_path = r'Electrical Data\MOSFET_ID_VDS.csv'
data = pd.read_csv(file_path)

# Use the exact column headers from the CSV file.
v_ds = data['V_DS (V)']
i_d = data['I_D (mA)']

plt.figure(figsize=(10, 6))  # a new window, 10 x 6 inches
plt.plot(v_ds, i_d, marker='o', linewidth=2, label='$V_{GS}$ = 2 V')
plt.xlabel('$V_{DS}$ (V)')
plt.ylabel('$I_D$ (mA)')
plt.title('Output characteristics')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)

plt.show()  # must be the LAST line