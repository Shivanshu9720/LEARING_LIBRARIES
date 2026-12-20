import time
import numpy as np
# ## PART 1: SPEED : we take 1CR item and add them 
# a = [i for i in range(10000000)]
# b = [i for i in range(10000000,20000000)]

# c = []
# ## adding them together :
# st = time.time()
# for i in range(len(a)):
#     c.append(a[i]+b[i])
# print(time.time()-st)

# ## ON NUMPY ARRY 
# a = np.arange(10000000)
# b = np.arange(10000000)
# st = time.time()
# c = a+b
# print(time.time()-st)

###💡 REASON : 
### 1. Numpy array are static means fixed sixe and a not refrential arry menas store item directly in memory not their adress :
### 2. while list is dynamic array (each time size double) and we store adress (pointer) , refrential array


# ## PART 2: MEMORY:
# a = [i for i in range(10000000)]
# import sys
# print(sys.getsizeof(a)) # tell about size !

# b = np.arange(10000000)
# print(sys.getsizeof(b))
# print()
# ## 💡it take almost same size because NUMPY use ' int64 'by DEFAULT, but we can reduce the size in numpy(flexibility) !
# b = np.arange(10000000, dtype=np.int32) # half :
# print(sys.getsizeof(b))
# b = np.arange(10000000, dtype=np.int16) # BUT AAP JITNE CHHOTE 'int' ME AAOGE UTNA CHHOTE NUMBER KO STORE KR SAKTE HO 
# print(sys.getsizeof(b))

### CONVENIENCE: 
### YOU can see addition in list need loop more code but numpy inn one line :


