import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
print("Python3123 :", sys.version.split()[0])
print("numpy3 :", np.__version__) 
print("pandas3 :", pd.__version__ )
print("matplotlib3:", matplotlib.__version__ )
print("25EC01021")
print("12/06/2007")


# a one-line smoke test of the plotting back-end
plt.plot([0, 1, 2, 3], [0, 1, 4, 9], marker="o")
plt.title("If you can see this window, the setup works123")
plt.xlabel("x"); plt.ylabel("x squared")
plt.grid(True)
plt.show()