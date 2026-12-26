import pandas as pd
import numpy as np


""" NOTE:
HERE WE LEARN DOING MATH OPERATION WITH PANDAS ON SERES DATASETS:
we know all methods and attributes are work on values of series by default :
"""

kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()


## 💡PART 1: COUNT:
## it does't count missing values , return total item/row, while size() counts missing values:

print(kohli)
print(kohli.count()) # return ---> no of rows

## 💡PART 2: SUM/PRODUCT:
## return total sum/product of series values:

# if i want total run:
# print(kohli.sum())
# print(kohli.product()) ## somewhere there is a zero number so o/p = 0

## 💡PART 3 :MEAN/MEDIAN/MODE/STD/VAR :

print(kohli.mean()) # give the avg of values/runs
print(kohli.median()) # middenl value
print()
print(kohli.mode()) # most occurence value
print(actor.mode()) ## most frequent/ occur item

print(kohli.std())
print(kohli.var())

## 💡PART 4: MAX/MIN:
## give us max/min values of series

# print(kohli.min()) # min runs
# print(kohli.max()) # max runs


## 💡PART 4: DESCRIBE:
## give as a summary of all math methods:

print(kohli.describe())

