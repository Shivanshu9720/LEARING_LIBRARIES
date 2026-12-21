import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-10,10,100) ## making 100 equi-distance points between -10 to 10
# print(x)
y = x

## 📌💡using plot function of matplotlib library it take two array of same shape (shape should be same ):
print(plt.plot([1,2,3,4,5],[0,4,8,12,10]))
plt.show()


##📌 PLAOTTING (Y = X) GRAPH:
## 🚨💡 using plot function of matplotlib library it take two array of same shape (shape should be same ):
print(plt.plot(x,y)) 
print(plt.plot(x,y, color = 'red')) # can add colors
plt.show()   # to show in terminal

##📌 PLAOTTING (Y = X**2) GRAPH:
y = x**2
print(plt.plot(x,y,color = 'black'))
plt.show()



# ##📌 PLAOTTING (Y = sin(x)) GRAPH:
y = np.sin(x)
print(plt.plot(x,y,color = 'black'))
plt.show()
print()



##📌 PLAOTTING (Y = xlog(x)) GRAPH:
y = x*np.log(x)  # element wise multiplication:
# print(np.log(x))
print(plt.plot(x,y,color = 'blue'))
plt.show()

##📌 PLAOTTING (sigmoid funciton) GRAPH:

y = 1/(1+np.exp(-x))
print(plt.plot(x,y,color = 'blue'))
plt.show()



