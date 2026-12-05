#Using mathematical functions 

import numpy as np

'''
Some functions that we are going to work with

np.sqrt()
np.square()
np.sum()
np.min()
np.max()
np.abs()
np.exp()
np.log()
np.sin()
np.cos()
np.round()
np.clip


numbers = np.array([-4,-3,-2,0,4,9,16,36])

root = np.sqrt(numbers)
square = np.square(numbers)
minimum = np.min(numbers)
maximum = np.max(numbers)
absolute = np.abs(numbers)
clip = np.clip(numbers,0,16)

print(f"The Square roots of {numbers} is {root}")
print(f"The square of {numbers} is {square}")
print(f"The minimum number in  {numbers} is {minimum}")
print(f"The maximum number in {numbers} is {maximum}")
print(f"The absolute of {numbers} is {absolute}")
print(f"We have bounded {numbers} between 0 and 16 and it produced: {clip}")


#Aggregation by axis

#So dealing with arrays, we are going to deal with the y-axis which is accross the columns which takes axis= 0 and the x-axis which is the rows takes the axis=1

'''

#Now let's work with some aggregations 

numbers_1 = np.array([[2,3,4],[5,6,7],[8,9,10]])

new = np.array([4,17,8])

mean_y = np.mean(numbers_1, afxis = 0)

mean_x = np.mean(numbers_1, axis = 1)





print(f"The mean of columns in {num} is {mean_y}")
print(f"The mean of the rows in the array is {mean_x}")

















