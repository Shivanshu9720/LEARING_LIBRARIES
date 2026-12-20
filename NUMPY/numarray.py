## NOTE : NAME OF FILE CAN'T BE 'numpy.py'❌
import numpy as np
## TIME DIFFERENCE BETWEEN ARRAY OR LIST :
## LIST :
# import time
# st = time.time()
# print([i**4 for i in range(9)])
# print(time.time()-st)

# ## ARRAY 
# st = time.time()
# print(np.arange(9)**4)
# print(time.time()-st)



## 📌 MAKING ARRAYS IN NUMPY 

# a = np.array((1,2,3,4,5))
# print(a)
# b = np.array([1,2,3,4])
# print(b)
# print(b.ndim) # NOTE :to check the dimention of array use .ndim method :

# print(type(a))

## TAKING INPUT FROM USER FOR 1D ARRAY :

# input().split() string ko todta hai, map(int, ...) unhe integer banata hai
# arr = np.array(list(map(int, input("Enter the Numbers (space dekar): ").split())))
#                 ## 🚨SAME AS MAKING LIST/TUPLE FROM USER !
# print(arr)         # Output: [10 20 30 40]
# print(type(arr))   # Output: <class 'numpy.ndarray'>

# # BY LOOPING CREATE 1D ARRAY : 
# # JUST CREATE LIST BY LOOP AND PUT IT IN NUMPY ARRAY ;

# n = int(input("Kitne elements chahiye? "))
# elements = []

# for i in range(n):
#     val = int(input(f"Element {i+1} daalein: "))
#     elements.append(val)

# arr = np.array(elements)
# print(arr)

## CREATING 2D ARRY BY USER OR BY SELF :
## FOR 2D ARRAY JUST PASS TWO LISTS OF SAME LENGTH:
# arr2d = np.array([[1,2,3],[4,5,6]]) # for 2d array both list should have same length:
# print(arr2d)
# print(arr2d.ndim) # to check dimention 

# FROM USER : 

# rows = int(input("Rows ki sankhya: "))
# cols = int(input("Columns ki sankhya: "))

# matrix = []
# print("Har row ke elements space dekar daalein:")

# for i in range(rows):
#     row = list(map(int, input(f"Row {i+1}: ").split())) # DURING INPUT PRINT row 1 :, row 2 :...
#     matrix.append(row)

# arr_2d = np.array(matrix)
# print("\n2D Array:")
# print(arr_2d)

## 📌 3D ARRAY
## FOR 3D ARRY JUST PASS 3 LISTS :
# arr3 = np.array([[[1,2,3],[4,5,6],[7,8,9]]])
# print(arr3)
# print(arr3.ndim)


## CREATING MULTI-DIMENTIONAL ARRAY : 
## FOR 1D , 2D , 3D ,4D ...
## 1. User se shape poochein (jaise 3D ke liye: 2 3 4, FOR 2d --> row colum 2 2 || for 4d 5 2 3 4)

# shape = tuple(map(int, input("Shape daalein (jaise 3D ke liye '2 2 3'): ").split()))

# # 2. Total elements calculate karein (2 * 2 * 3 = 12)
# total_elements = np.prod(shape)

# # 3. Saare numbers ek saath input lein aur reshape kar dein
# elements = list(map(int, input(f"Total {total_elements} numbers space dekar daalein: ").split()))
# arr = np.array(elements).reshape(shape)

# print("\nMultidimensional Array:")
# print(arr)
# print("Dimensions (ndim):", arr.ndim)



## next way by self🎯
# arr = np.array([1,2,3,4,5,6], ndmin = 4 ) # ndmin --> for telling dimention
# print(arr) # just nornal look 
# # print(arr.reshape(5,2,3,3)) # reshape() --> to break into row and coloum and blocks total element 5*2*2*2*2
# print(arr.ndim)


# ## PART 1: ALL ELEMENTS ARE ZEROS:
# print(np.zeros(5)) # 1D
# print()
# print(np.zeros((3,4))) # 2D
# print()
# print(np.zeros((2,2,2))) # 3D

# ## PART 2: ALL ELEMENTS ARE ONE'S:
# print(np.ones((4)))
# print()
# print(np.ones((3,3))) # 2d 

## PART 3: EMPTY ARRAY
# print(np.empty(4)) # 
# print(np.empty((2,3))) # 2D

## PART 4 : ELEMENT IN A RANGE :
# print(np.arange(4))
# print(np.arange(10,20))

# ## PART 5 : DIAGONAL ELEMENT ARE ONE'S:
# print(np.eye(3)) # 3 --> means 3*3 matrix 2D
# print()
# print(np.eye(3,5)) # 3*5 matrix 2D


##📌 ARRAY OPERATIONS 💡
## SCALAR OPERATIONS:

# a1 = np.arange(12).reshape(3,4)
# a2 = np.arange(12,24).reshape(3,4)
# print(a1)
# print()
# print( a1**2)
# print()
# print(a1+5)
# print()
# print(a1/3)

## 💡RELATIONAL OPERATION:
# print(a2)
# print(a2>5) ## checking does all elements of a2 is greater then 5
# print(a2>25)
# print(a2==15)
# print(a2<15)
# print(a1<a2)


## 🎯PART 3 : VECTOR OPERATION : ORDER/SHAPE SHOULD BE SAME ! BETWEEN TWO MATRIX/ARRAY:
# print(a1)
# print(a2)
# print()
# print(a1*a2)
# print(a1/a2)


##💡 ROUND FUNCTION  : ROUND WORKS AS ONLY ROUNDOFF
# a4 = np.random.random((3,4))*100 # each elements are float 
# print(a4)
# print(np.round(a4))
# print(np.round(np.random.random((2,3))*100))

## FLOOR : FLOOR WORK AS 6.9 --> 6
# print(np.floor(np.random.random((2,3))*100))

## CEIL : FLOOR WORK AS 6.9 --> 7
# print(np.ceil(np.random.random((2,3))*100))
