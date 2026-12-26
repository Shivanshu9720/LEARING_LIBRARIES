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


# # print(kohli)
# # print(kohli[12])
# # # print(kohli[0]) # not beacuse custom index is int and does not have 0 index:
# # print(actor[0])

# print(actor)
# print()
# # 🚨using custom index :

# print(actor['Company (film)']) # using index label it give you the value on this index :
# print(actor['Battalion 609'])

# print(actor[-1]) # 🚨if your index are string then on -ve index it always throw the last value of series:


#---------------------------------------------------------------------------------------------------

## 📌💡 SLICING :
## series[start index: stop(not include):step]

print(kohli)
print(kohli[2]) # give you run on index 2 using csv file index:
print(kohli[:10])

print(actor[0:10:2]) # index string so i can use pandas default index 
print(actor[:'Manikarnika: The Queen of Jhansi':2]) # stop are included (●'◡'●) # using custom index ,same output:

print(actor['Aankhen (2002 film)']) # using label :

## FANCY INDEXING :
## when you want grab random value just pass a list of index

print(actor[[0,2,3,6]]) # using pandas default index
print(actor[['Uri: The Surgical Strike','The Accidental Prime Minister (film)','The Accidental Prime Minister (film)']]) # using custom (●'◡'●)


