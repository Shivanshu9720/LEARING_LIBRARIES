import numpy as np
##📌 ITERATION ON NUMPY ARRAY :
a1 = np.arange(10)
a2 = np.arange(12).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
print(a1)
print()
print(a2)
print()
print(a3)


## FOR ON 1D ARRAY :  
for i in a1: # 1D
    print(i)
for i in a2: # print each row on each iteration : 2D
    print(i)
print()
for i in a3 :# 3D : print each block on each iteration:
    print(i)


## TO PRINT EACH ITEM OF MATRIX USE : np.nditer()
for i in np.nditer (a1):
    print(i)
print()
for i in np.nditer (a2):
    print(i)
for i in  np.nditer (a3):
    print(i)

