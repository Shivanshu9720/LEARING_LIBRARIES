import numpy as np

## 📌STACKING : MERGING TWO ARRAY NOT PLUSING AND ADDITION OF ELEMENT :
## it inc the size of row or coloum when merge :
## NOTE: FOR MERGING SHAPE/ORDER SHOULD BE SAME:
## NOTE : YOU CAN STACK OR SPLIT MORE THEN TWO ARRAY/MATRICES 🎯:


a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a4 = np.arange(12,24).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
# print(a1)
# print()
# print(a2)
# print()
# print(a3)

## PART 1: HORIZONTALLY : inc the coloum size 
print(a2)
print(a4)
print()
print(np.hstack((a2,a4))) # take one argument so in tuple 💡
print()
## PART 2:VERTICAL : inc the row size 
print(np.vstack((a2,a4))) 
print()


## 📌SPLITTING : JUST OPPOSITE OF STACK : DIVIDE WHERE ADD (jaha stack ne joda wahi se totega)

## PART 1: HORIZONTALLY : break vertically
print(a4)
print()
print(np.hsplit(a4,2)) # --> (array, number of equal part in which you want to divide)
print()

## PART 2:VERTICAL: break horizonattly 
print(np.vsplit(a4,3)) 