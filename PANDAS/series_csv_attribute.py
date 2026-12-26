import pandas as pd
import numpy as np

## -----------------------------------------------------------------------------------

"""🚨📌 MAKING SERIES WITH READ_CSV (on the bases of real data sets)
    ALSO SERIES METHODS: """



# NOTE: SUBS.CSV it is over fist real data set file which contain a data of number of subscriber on a channel in whole year

##------------------------------------------------------------------------------------------

# subs_file = pd.read_csv("/mnt/l/DATA-SET/subs.csv") ## --> ("/mnt/1/foldernamejismeh/csvfilename.csv")
# print(subs_file) 
# print(type(subs_file)) ## type dataframe

##🚨BECAUSE NOW WE ARE WORKING ON SERIES DATA SET THAT'S WHY CONVERTING IN SERIES DATA  SET:
# to convert in series data set use a method called --> .squeeze():


subs_file = pd.read_csv("/mnt/l/DATA-SET/subs.csv").squeeze()
# print(type(subs_file)) # series --> use .squeeze()
# print(subs_file) 


#📌 NOTE: KOHLI IPL CSV FILE : MATCH VS RUN 💡
kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv").squeeze() ## dont use /mnt/one/


#-------------------------------------------------------------------------------------------

##📌 NOTE💡:
# if you have multiple coloums in you csv file you can make index kisi specific colum ko 

# file = pd.read_csv(path, index_col='coloum name of csv file').squeeze()


kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
# print(kohli)


#📌 NOTE: MOVIE NAME VS ACTOR:

actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()
# print(actor)

#--------------------------------------------------------------------

## 📌🚨 SERIES METHODS:
#   ------------------------ #

## 💡PART 1: HEAD/TAIL:
## looking a sample of data from top or bottom

# print(subs_file.head()) # by default 5 row look up
# print(subs_file.head(7)) # you can change (how much data you want to look)
# print()



# print(kohli.head(12))
# print()
# print(kohli.tail()) # you can control no of row look up:
# print(kohli.tail(8)) # looking up from bottom



## 💡PART 2: SAMPLE:
## show you one row from data set randomly:

# print(actor.sample()) # 🚨here also you can control how much you wnat
# print(actor.sample(10)) # give you randomly 10 sample :


## 💡PART 3: COUNT VALUE:
## tells the freq of values (occurence) , tell you how many time any row/ value are repeat : in dec order (●'◡'●)

print(actor.value_counts())
print(subs_file.value_counts()) # how many time you get equal subs on many days :

## 💡PART 5: SORTING:
## 1. sorting value: " sort the value of series (not do permanent change in original series)"
## seri.sort_values(ascending=false,inplace=False)

# print(kohli.sort_values()) # by default inc order:
# print(kohli.sort_values(ascending=False)) # for dec order:

"""NOTE if you want to change you original series ,(but don't do this)"""
# kohli.sort_values(inplace=True)
# print(kohli)


#---------------------------------------------------------------------------------------------
"""" NOTE : Because using methods() of series return also a series so you can use multiple methods on 
    series called 'method chaining'

"""
## 🚨METHOD CHAINING:
## let say you want to get highest run:

# print(kohli.sort_values()) # give you highest at bottom : also return a series :
# print(kohli.sort_values().tail(1)) # look at first tail : row and coloum/value
# print(kohli.sort_values().tail(1).values) # to look only values : return a numpy array:
# print()
# print(kohli.sort_values().tail(1).values[0]) # get the value from array

#-----------------------------------------------------------------------------



## 1. sorting index: just like sorting value here you sort the index: 
# print(actor) # here movie is index name we can sort then alphabatically:

# print(actor.sort_index())
# print(actor.sort_index(ascending=False))
# # print(actor.sort_index(inplace=True)) # dont use ❌


#---------------------------------------------------------------------------------------------------------




