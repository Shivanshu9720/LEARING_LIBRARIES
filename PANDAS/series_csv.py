import pandas as pd
import numpy as np


1. 
	• # * -> Light Green (Headings ke liye best)
	• # ! -> Red / Alert (Important notes aur warnings ke liye)
	• # ? -> Blue (Questions ya doubts ke liye)
	• # TODO -> Orange (Aage kya practice karna hai uske liye)
	• # -> Normal Grey/Green (Normal explanation ke liye)


# *📌🚨 MAKING SERIES WITH READ_CSV (on the bases of real data sets)
# ! ALSO SERIES METHODS:



# NOTE: SUBS.CSV it is over fist real data set file which contain a data of number of subscriber on a channel in whole year

# subs_file = pd.read_csv("/mnt/l/DATA-SET/subs.csv") ## --> ("/mnt/1/foldernamejismeh/csvfilename.csv")
# print(subs_file) 
# print(type(subs_file)) ## type dataframe

##🚨BECAUSE NOW WE ARE WORKING ON SERIES DATA SET THAT'S WHY CONVERTING IN SERIES DATA  SET:
# to convert in series data set:
subs_file = pd.read_csv("/mnt/l/DATA-SET/subs.csv").squeeze()
# print(type(subs_file)) # series --> use .squeeze()
# print(subs_file) 


#📌 NOTE: KOHLI IPL CSV FILE : MATCH VS RUN 💡
kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv").squeeze() ## dont use /mnt/one/

##📌 NOTE💡:
# if you have multiple coloums in you csv file you can make index kisi specific colum ko 
# file = pd.read_csv(path, index_col='coloum name of csv file').squeeze()


kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
# print(kohli)


#📌 NOTE: MOVIE NAME VS ACTOR:

actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()
# print(actor)


## 📌🚨 SERIES METHODS:

## 💡PART 1: HEAD/TAIL:
## looking a sample of data from top or bottom

# print(subs_file.head()) # by default 5 row look up
# print(subs_file.head(7)) # you can change 
# print()



# print(kohli.head(12))
# print()
# print(kohli.tail()) # you can control no of row look up:
# print(kohli.tail(8)) # looking up from bottom

## 💡PART 2: SAMPLE:
## show you one row from data set randomly:

print(actor.sample()) # 🚨here also you can control how much you wnat
print(actor.sample(10)) # give you randomly 10 sample :
