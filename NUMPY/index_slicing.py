import numpy as np


## INDEXING : 🎯
a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4) # 2D
a3 = np.arange(8).reshape(2,2,2) # (no. of 2D array/Block , row in each block, coloum in each block) 3D 
## IN 1D ARRAY ! JUST LIKE PYTHON :💡
# print(a1)
# # O/P = [0 1 2 3 4 5 6 7 8 9]
# print(a1[-1]) # 9 
# print(a1[0]) # 0
# print(a1[1]) # 1

## 2D ARRAY YOU HAVE TO TELL [ROW,COLOUM]💡
# print(a2)
# O/P = [[ 0  1  2  3]
#        [ 4  5  6  7]
#        [ 8  9 10 11]]

# print(a2[2,1]) # row = 2 ,coloum = 1
# print(a2[0,0])
# print(a2[2,3]) # row = 2 , coloum = 3, element = 11


## 3D ARRAY : YOU HAVE TO TELL [block,row of block , coloum of block] 💡
# print(a3)
# ## O/P = [[[0 1]  # FIRST 2D ARRY : block 0
# #          [2 3]]

# #         [[4 5]   # SECOND 2D ARRY : block 1
# #          [6 7]]]

# print(a3[0,0,0])
# print(a3[0,1,1])
# print(a3[1,0,1])
# print(a3[1,1,0])


## SLICING 🎯
## 1D ARRAY JUST LIKE PYTHON LIST: [START:STOP:STEP] --> STOP NOT INCLUDED:💡
# print(a1)
# # O/P = [0 1 2 3 4 5 6 7 8 9]
# print(a1[2:5])
# print(a1[2:5:2])
# print(a1[2:]) # till whole length


## 2D ARRAY : YOU HAVE TO TELL [ROW,COLOUM] : YAHA COMMOMA (,) LAGTA H 💡
##  🎯 FOR 2D --> array[strat:stop:step , start:stop:step] NOTE: stop not include!

# print(a2)
# O/P = [[ 0  1  2  3]
#        [ 4  5  6  7] 
#        [ 8  9 10 11]]

# print(a2[0,:]) # means row = 0 and whole coloum NOTE: COMMA IS IMP (,)
# print(a2[:,0]) # row whole and coloum 1 
# print(a2[1:,1:3]) # row 1 to whole and coloum 1 to 2 ,3 not included:

# # ❓ if we want 0,3,8,11 : corner element:
# print(a2[::2,::3]) 
# print()


# # ❓ if we want 1,3,9,11 :
# # IST WE TAKE ROW
# print(a2[::2])   # [[ 0  1  2  3]
# #                   [ 8  9 10 11]
# #now slice the coloum you needed: 
# print(a2[1::2])
# print(a2[::2,1::2]) # final ans !

# # ❓ if we want 4,7 :
# print(a2[1::2,::3])
# print(a2[1,::3])

# # ❓ if we want 1,2,3 , 5,5,7 :
# print(a2[:2,1::])




## 📌 3D ARRAY : YOU HAVE TO TELL💡
## --> a[start:stop:step , start:stop:step , start:stop:step] --> [select/slice block , slice row of selected row , slice coloum]
a3 = np.arange(27).reshape(3,3,3)
# print(a3)
# O/P = [[[ 0  1  2]
      #   [ 3  4  5]
      #   [ 6  7  8]]

      #  [[ 9 10 11]
      #   [12 13 14]
      #   [15 16 17]]

      #  [[18 19 20]
      #   [21 22 23]
      #   [24 25 26]]]

##❓get the block 1:
# print(a3[1])
# print()
# # ❓get the block 2,1:
# print(a3[1:])
# print()
# # ❓get the block 0, row 1 if start index 0:
# print(a3[::3,1::2])
# print(a3[0,1,:]) # --> block 0 , row 1, coloum all so (:) ...!

# ❓get the block 1 , coloum 1 , row all :
# print(a3[1,:,1]) 

# ❓get the block 2 , row 1,2 : coloum 1,2: 22,23,25,26
# print(a3[2,1:,1:])

# ❓get the  0,2,18,20
# block 1,2 and block 1 row 0 and colum 0, 2 and block 2 row 0 coloum 0,2 💡
## see row and colum commom h !
## select the block and cut it 😊
# print(a3[0::2,0,0::2])

