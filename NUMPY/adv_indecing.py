import numpy as np

## METHOD: TO TAKE A ARRAY WITH RANDOM ELEMENT IN GIVEN RANGE :
## USE THIS np.random.randint(start,end,no of element)
a = np.random.randint(1,100,24).reshape(6,4)
print(a)
print()





## BOOLEAN INDECING : --> a[condition/boolen array] 
## use the boolean indexing when you need to grab the element on the bases of condition :
## NOTE : ONLY GRAB TRUE VALUES : 
print((a>50) &( a%2 ==0)) # ❌NOTE: not use AND/OR operater for boolen use ' bit wise operator ' :
print(a[(a>50) &( a%2 ==0)])
# print(a[(a>50) and ( a%2 ==0)]) # not work ❌
print(a[(a>50)  | ( a%2 ==0)]) # using OR as | ..

## PROBLEM : NOT DIVISIBLE BY 7 
print(a[~(a%7==0)]) # using NOT ! operator as ' ~ '
print(a[a%7 !=0]) # work as same 


