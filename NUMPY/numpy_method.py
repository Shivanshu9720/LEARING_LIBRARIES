## NOTE: ALWAYS READ DOCUMENTATION OF NUMPY FOR DETAILD KNOWLEDGE:
## LINK : https://numpy.org/doc/2.4/reference/routines.html
## LINK : https://numpy.org/doc/2.4/reference/routines.sort.html
import numpy as np

## 📌🚨 SORTING: np.sort(array, axis , kind= sort-algo , order ):
# a = np.random.randint(1,100,15)
# # print(a)
# # print()
# # print(np.sort(a))


# b = np.random.randint(1,100,24).reshape(6,4)
# print(b)
# print()
# print(np.sort(b)) # by default row wise sorting happend 
# print(np.sort(b,axis=0)) # because for coloum axis = 0 ,row axis = 1
# print()
# print(np.sort(b,axis=0,kind='mergesort')) # by default use 'quicksort'

# ## 🚨for reverse sorting (descending order) use : np.sort(array)[::-1]
# print()
# print(np.sort(a)[::-1])
# print(np.sort(b,axis=0)[::-1]) # because for coloum axis = 0 ,row axis = 1



## 🚨📌 APPEND: np.append(array, value,axis)
## append value at the end of mentioned axis of array:
## NOTE : value can be --> array, number, etc
## if axis not given it convet N-DIMEN into 1D Fist:

# a = np.arange(12)
# print(a)
# print(np.append(a,400))

b = np.arange(12).reshape(3,4)
print(b)
# if i want add a new colum with all elements as 1 and the end of coloum
print(np.append(b,np.ones((b.shape[0],1)),axis=1))
# the work of b.shape[0],1 --> creates a 2D column vector of ones : arry.shape --> return a tuple of dimention so
## b.shape --> (3,4)
## here b.shape[0] --> indexing of tuple : return 3



