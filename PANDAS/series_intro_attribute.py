import pandas as pd
import numpy as np


## SERIES IS A DATA SET IN PANDAS LIKE IN PYTHON DIC , TUPLE,SET ..:

## MAKING SERIES USING LIST/ARRAY:
## 📌💡🚨 pd.Series(value/array,index=None, name=None)

## SERIES OF STRING:

country = ['india','pak','usa','nepal']
print(pd.Series(country)) 
## NOTE: dtype=object means values are string :


runs = [12,15,50,66,98]
print(pd.Series(runs))


## 🚨💡MAKING CUSTOM INDEX:

marks = [30,40,50,99]
subject = ['math','english','hindi','science']
# making subject as index:

marks1 = pd.Series(marks,index=subject)
print(marks1)

## 🚨💡GIVING NAME TO THE YOUR SERIES FOR REFERENCE:

marks = [30,60,100,99]
subject = ['math','english','hindi','science']
marks2 = pd.Series(marks,index=subject,name='shivansh ke marks')
print(marks2)

## MAKING SERIES USING DICTIONARY :

marks= {
    'math':99,'science':70,'hindi':50,'art':np.nan
}
print()
marks3 = pd.Series(marks,name='divyanshu ke marks')
print(marks3)

""" all series attribute and methods are works on seires value / columns ,
to work on index you tell seperately
NOTE: in series string --> called object data type and missing value --> float (●'◡'●)
"""

#---------------------------------------------------------------------------------------------------
## 🚨💡 SERIES (class) ATTRIBUTES:

##💡 PART 1: SIZE :
## tell the number of rows/value of your series ,also it count missing values

print(marks3.size)
## but count() method only count the total values / row in seris 
print(marks3.count())

##💡 PART 2: DTYPE :
## tell you about your series value data type:

print(marks3.dtype)

##💡 PART 3: SERIES NAME :
print(marks3.name)

##💡 PART 4: IS QNIQUE :
## tell you that all the values of series are unique or not --> return Ture/False :

print(marks3.is_unique)

##💡 PART 5: INDEX : --> return all index of series in numpy array

print(marks3.index)

##💡 PART 6: VALUES : # --> return all values of a series in a numpy array:
print(marks3.values)
print(type(marks3.values))

