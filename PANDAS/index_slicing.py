import pandas as pd
import numpy as np


""" NOTE:
HERE WE LEARN INDEXING OR SLICING ON SERES DATASETS:

"""

kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()

## 📌💡INDEXING: (-VE INDEXING NOT WORK ON IF YOUR INDEX IS NUMBERS OR IF CHARECTER THEN IT THROW BACK LAST ITEM)

x = pd.Series([1,2,3,43,54,36])
print(x[4])

""" NOTE: only ,if you have custom index as string not int then you can use both 
   1. pandas default index which  start from 0,1,2,...
   2. your custom index for perticular value
"""


print(kohli)
print(kohli[12])
# print(kohli[0]) # not beacuse custom index is int and does not have 0 index:
print(actor[0])
print(actor)
print(actor['Company (film)'])



## 📌💡 SLICING :


print(kohli[2])
print(actor['Aankhen (2002 film)'])