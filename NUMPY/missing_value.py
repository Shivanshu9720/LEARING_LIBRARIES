import numpy as np 

## WHEN YOU HAVE SOME MISSING VALUE IN YOUR DATA LIKE NAME , NUMBERS , ADRESS ETC 
## AND YOU WANT TO REMOVE ALL MISSING VALUE 

a = np.array([1,2,3,4,np.nan,9,7,np.nan,6,9,10]) # np.nan --> act as unkown value or missing value (missing details)

## to grab know value : use boolean indexing :
print(a)
print()

print(np.isnan(a)) ## give true false array true if there is a missing value (nan)
print(a[np.isnan(a)]) ## give's all missing values 
print()
print(a[~(np.isnan(a))]) ## knowing values: 