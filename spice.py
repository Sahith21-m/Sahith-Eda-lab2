import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

q = 1.60218e-19         
eps_0 = 8.85418e-12     
eps_ox = 3.9 * eps_0    
eps_si = 11.7 * eps_0   
k = 1.38065e-23         
T = 300                 
t_ox = 10e-9            # Oxide thickness (m)
N_A = 10e22             # Substrate doping (m^-3)
Q_F_density = 1e16      # Fixed charge density (m^-2) 
Q_F = q * Q_F_density   # Fixed oxide charge 
W = 4e-6                # Channel width (m)
L = 0.18e-6             # Channel length (m)
mu_n = 0.04             # Mobility (m^2/V.s) [400 cm^2/V.s]
Phi_m = 4.1             # Work Function (eV)
n_i = 1.5e16            # Intrinsic carrier concentration (m^-3)
# Thermal Voltage
V_t = (k * T) / q       # ~ 0.0259 V
l = 0.1

# Oxide Capacitance per unit area
C_ox = eps_ox / t_ox    # F/m^2

# Fermi Potential
phi_f = V_t * np.log(N_A / n_i)

# Silicon Work Function
chi_si = 4.05           # Electron affinity of Silicon (eV)
E_g = 1.12              # Silicon Band Gap (eV)
Phi_s = chi_si + (E_g / 2) + phi_f+6*V_t

# Flat-band Voltage
Phi_ms = Phi_m - Phi_s
V_FB = Phi_ms - (Q_F / C_ox)

# Depletion Layer Charge
Q_B = np.sqrt(2 * q * eps_si * N_A * (2 * phi_f))

# Threshold Voltage (V_T)
V_T = V_FB + 2 * phi_f + (Q_B / C_ox)

# Transconductance Parameter (Beta)
beta = mu_n * C_ox * (W / L)
print(f"Calculated Threshold Voltage (V_T): {V_T:.3f} V")
print(f"Calculated Beta (Gain factor): {beta * 1e3:.3f} mA/V^2")

# Spice Level-1

V_DS_vals = np.linspace(0, 4, 400)
V_GS_list = [1.0, 2.0, 3.0]

plt.figure(1,figsize=(10, 6))
for V_GS in V_GS_list:
    I_D_vals = []
    V_DS_sat = V_GS - V_T
    for V_DS in V_DS_vals:
            if V_GS < V_T:
                # Cut-off Region
                I_D = 0.0
            elif V_DS < V_DS_sat:
                # Linear Region
                I_D = beta * ((V_GS - V_T) * V_DS - 0.5 * (V_DS**2))
            else:
                # Saturation Region
                I_D = 0.5 * beta * ((V_GS - V_T)**2)
            I_D_vals.append(I_D)  # Convert to mA
    plt.plot(V_DS_vals, I_D_vals, label=f'V_GS = {V_GS} V')
plt.title('MOSFET $I_D - V_{DS}$ Curves (SPICE Level 1 Model)', fontsize=14)
plt.xlabel('$V_{DS}$ (V)', fontsize=12)
plt.ylabel('$I_D$ (mA)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=11)
plt.tight_layout()

plt.savefig('MOSFET_Level1_ID_VDS.png', dpi=350)
# ==========================================
# FIGURE 2: SPICE LEVEL 3 MODEL
# ==========================================

alpha = 1.14

plt.figure(2, figsize=(10, 6))

for V_GS in V_GS_list:
    I_D_vals3 = []
    V_DS_sat3 = (V_GS - V_T)/alpha
    for V_DS in V_DS_vals:
            if V_GS < V_T:
                # Cut-off Region
                I_D = 0.0
            elif V_DS < V_DS_sat3:
                # Linear Region
                I_D = beta * ((V_GS - V_T) * V_DS - 0.5 * alpha*(V_DS**2))*(1+l*(V_DS))
            else:
                # Saturation Region
                I_D = 0.5 * beta * ((V_GS - V_T)**2)/alpha*(1+l*(V_DS))
            I_D_vals3.append(I_D) 
    plt.plot(V_DS_vals, I_D_vals3, label=f'V_GS = {V_GS} V')
  

plt.title("MOSFET $I_D - V_{DS}$ Curves (SPICE Level 3 Model)", fontsize=14)
plt.xlabel("$V_{DS}$ (V)", fontsize=12)
plt.ylabel("$I_D$ (mA)", fontsize=12)
plt.grid(True, linestyle="--", alpha=0.7)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig("MOSFET_Level3_ID_VDS.png", dpi=350)



plt.show()