import pandas as pd
file_path = r'Electrical Data\MOSFET_ID_VGS.csv'
df = pd.read_csv(file_path)
print(df.head()) # the first five rows
print(df.columns) # the exact column names -- check these!
print(df.shape) # (rows, columns)
print(df.describe()) # min, max, mean of every numeric column