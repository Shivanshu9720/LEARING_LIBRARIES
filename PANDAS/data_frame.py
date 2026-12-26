import pandas as pd
import numpy as np

## CREATING DATA FRAME SETS :

# ## 1. USING LIST : 2D nested list

# student_data = [
#         [100,80,10],
#         [90,70,7],
#         [120,100,14]

# ]

# student = pd.DataFrame(student_data,columns=['IQ','Marks','Package'])
# print(student)


# ## USING DICTIONARY # keys are becomes coloums :
# student_dic = {
#     'Iq':[100,90,20],
#     'Marks':[80,70,100],
#     'Package':[10,7,14]

# }

# print()
# print(pd.DataFrame(student_dic))


## USING READ CSV :# in real world you use csv's file not make data sets:(●'◡'●)
movie = pd.read_csv("/mnt/l/DATA-SET/movies.csv")
match = pd.read_csv("/mnt/l/DATA-SET/ipl-matches.csv")
print(movie)
print(match)