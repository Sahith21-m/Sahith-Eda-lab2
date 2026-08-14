import pandas as pd 
import matplotlib.pyplot as plt  
import numpy as np
file_path = r'Electrical Data\Diode_IV_Temperature.csv'
data = pd.read_csv(file_path)
plt.figure(figsize=(10, 6))
for T, group in data.groupby('T (C)'):
    plt.plot(
        group['V (V)'],  
        group['I (mA)'],  
        marker='o',  
        
        linewidth=2,  
        label=f'Temperature = {T} °C'
    )
plt.xlabel('Voltage (V)')
plt.ylabel('Current (mA)')
plt.title('I-V Characteristics across Temperatures')
plt.legend(title='Temperature')
plt.grid(True)
plt.savefig('I-V_Temperatures.png', dpi=350)
plt.show()