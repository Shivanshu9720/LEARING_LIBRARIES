import numpy as np

## YOU CAN CONVERT ANY MATH FORMULA INTO NUMPY AS PYTHON CODE AND DO FAST CALCULATION:
##💡🚨 SIGMOID FUNCTION : 

def sigmoid (array):
    return 1/(1 + np.exp(-(array)))

a = np.arange(10)
print(sigmoid(a))
print()

##🚨💡 MEAN SQUARED ERROR : it is a loss function which tells us about prediction error :


actual = np.random.randint(1,50,15)
predicted = np.random.randint(1,50,15) ## predict by ml algorithms

def MSE (actual,predicated):
    return np.mean((actual-predicted)**2) ## mean give as average means do summation and then divide by total number of item n 
print(MSE(actual,predicted))



