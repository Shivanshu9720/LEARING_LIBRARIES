import numpy as np

a = np.arange(6).reshape(2,3)
b = np.arange(3).reshape(1,3)  # both have different shape 

print(a)
## O/P = [[0 1 2]
##        [3 4 5]]
print()

print(b)

##    [[0 1 2]] 

print(a+b)    ## 🚨💡 IN math you can't add two matrix of diff shape but can in NUMPY 
                   ## here numpy use his broadcast rule and add them :
## O/P = [[0 2 4]
##        [3 5 7]]



   