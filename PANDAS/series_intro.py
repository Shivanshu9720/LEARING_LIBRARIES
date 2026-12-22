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
    'math':99,'science':70,'hindi':50
}
print(pd.Series(marks,name='Divyanshu ke marks'))



## 🚨💡 SERIES (class) ATTRIBUTES:


