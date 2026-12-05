import numpy as np

list = [[1,2,3],[4,5,6]]

numbers = np.array(list,dtype=np.int32) #creating numpy array

#checking the numpy attributes

#ndim - number of dimentions|determining the number of dimensions
print(numbers.ndim)

#shape - checking the shape of the array
print(numbers.shape)

#size - checking the unique elements in the array
print(numbers.shape)

#dtype - checking the data type of the array
print(numbers.dtype)


#changing from one datatype to the other we use the astype() function

numbers_1 = numbers.astype(np.int64) #changing type from np.int32 to np.int64

print(numbers_1.dtype) #Displaying the results

# creating a numpy array of floats

list_1 = [[1.0,1.5,2.0,2.5],[3.0,3.5,4.0,4.5]]
flo = np.array(list_1)
flo_1 = flo.astype(np.float32)


print(flo.shape)
print(flo.dtype)
print(flo_1.dtype)


#Working with the boolean data type
bool =  flo > 1.5 #checking each element to see if it pass/not; if pass: True else False
bool_num = flo[bool] #crates a list with all the numbers that passed

print(bool)
print(bool_num)




