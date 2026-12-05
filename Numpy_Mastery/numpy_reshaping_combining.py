
#In this course I am going to learn on how to reshape and combine arrays using numpy.

import numpy as np

data = np.arange(1,17) #generating a one dimentional array from one to 13

r_data = data.reshape(4,4) #reshaping data from one dimension to 4 dimension

rr_data = r_data.reshape(2,8) #reshaping r_data from 4 dimension to 2 by 8

data_r = rr_data.reshape(8,2)  # reshaping rr_data from 2 by 8 to 8 by 2 


print(r_data)
print(rr_data)
print(data_r)

'''
From working with the matrix above, I observed that for you to reshape one matrix to another, they must have the same number of elements and when you multiply the row and columns of the each matrix, you must get the number of elements in that matrix.

'''

#Let's learn about flattening of matrixs or arrays. We were able to reshape the arrays above so now I am going to reverse the process.

data_flattened_1 = data_r.flatten()
data_flattened_2 = r_data.flatten()
data_flattened_3 = rr_data.flatten()
checker = np.random.default_rng().integers(50,100) #generated a random array for checking how the logic would handle unequal elements

#checking if all the flattened arrays are equal to the original data. I used the np.array_equal() funtion but I could also use the np.all() too.

if (np.array_equal(data_flattened_1,data_flattened_2) & np.array_equal(data_flattened_2,data_flattened_3)):
    print("The flattened arrays are the same as the original array")
else:
    print("The flattened arrays are not equal to the original arrays")




#Now let's go deep into joining and combining arrays
data_1 = np.array([[1,2],[3,4],[5,6]])
data_2 = np.array([[6,7],[8,9],[10,11]])

new_data = np.concatenate((data_1,data_2))

print(new_data)

