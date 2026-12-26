import pandas as pd 
import matplotlib.pyplot as plt

actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()
kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
# runs = {'0':1,'1':20,'3':30}
runs = [1,20,30,40]
run = pd.Series(runs, name='score')
# run[4] = 100
# print(run)

## FANCY INDEXING:

# run[[0,3,4]]= [0,0,1]
# print(run)


# using label:
# print(actor)
# print(actor['Awara Paagal Deewana']) # old
# actor['Awara Paagal Deewana'] = 'dil sambhal ja jra'
# # print(actor)
# print(actor['Awara Paagal Deewana']) # new


# print('0' in score)❌
# print(0 in run)
# print(4 in run
# )
# print(run*6)

# print(400 not in run.values)
# print(30 in run.values)

## BOOLEAN INDEXING:

# print(run)
# print(run<30)
# print()
# print(run[run<30])


#----------------------------------------------------------------------------------------------------------#

""" NOTE : PLOTTING GRAPH USING PANDAS .plot()
 series_variable.plot(kind='bar' or 'pie' by default 2d line , color = 'blue' or black etc)
 by default index taken as x axis and coloum/value as y axis: """

# run.plot()
# plt.show()

# run.plot(kind='bar',color='red')
# run.plot(kind='pie',color='black')
# actor.value_counts().head(20).plot(kind='pie',color='black') # grab only 20 value and top 20 actor
# plt.show()


#---------------------------------------------------------------------------------------------------

## PART 3: APPLY: 
## using apply method on series you can run you custom function on series values:

# # question 1 ??:
# # i want the captilize the actor name and grap thier first name only not last name :

# print(actor.apply(lambda x:x.split() )) # value ko list me bna kr seprate kr dega 
# print(actor.apply(lambda x : x.split()[0])) # x become series value :

# # question 2 ??:
# # i want if the runs ager greater then avg run then called it good runs else bad runs

# print(kohli.apply(lambda x : 'good run' if x> kohli.mean() else 'bad run'))

#---------------------------------------------------------------------------------------------------
 ## COPY & VIEW :

# print(kohli)
score = kohli.head(5) ## head(), .view() are save the view of kohli (original data) so if you make any change
## in socore it reflect on kohli original data set , so always use .copy()
# print(score) # 
# score[1] = 500
# print(score)
# print(kohli)


score = kohli.head(5).copy()
score[1] = 500
print(score)
print(kohli) # not change


