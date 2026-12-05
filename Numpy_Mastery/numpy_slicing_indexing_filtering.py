import numpy as np

#indexing is locating an element in a list/ array

array_1 = np.array([1,2,3,4,5,6,7,8,9])

print(array_1[0]) #Get the fist element of the array

print(array_1[-1]) #g the last element os the array

#slicing helps you to get some part of the array

print(array_1[1:6]) #gets from the 2nd element to the number before the index 6

print(array_1[:8:2]) #It gets elements from index 0 with a step of 2

#Boolean Filtering is the process of filtering some elements in the array due to a particular condition

cond = array_1 >= 5 #It crates an array with the boolean check on each element of the array_1

passed = array_1[cond] #filtering the elements that passed the condition

print(passed)


#Trying the logic on multiple dimentional arrays

array_2 = np.array([[2,4,6],[1,3,5],[8,10,12],[7,9,11]]) #creating a 4 row by 3 column array

print(array_2.shape) 

print(f"first row is {array_2[0]}, second row is {array_2[1]} and third row is {array_2[2]}")
print(array_2[:,1])

#Trying to filter the rows in array_2 whose sum is grater than or equal to 20

bool = [] #created an empty list

for i in array_2:
	bool.append(i.sum() >= 20) #runned the condition on each of the rows in the array and sent it to the boo list

bool_1 = np.array(bool) #Turned the bool list into an array

filtered = array_2[bool_1] #filtered the rows which has sum greater than or equal to 20

print(bool_1)

print(filtered)


#Filtering with other tenary operators

array_3 = np.array([2,4,6,8,10,12,14,16])

filt = (array_3>=5) & (array_3<=15) #using & to form an array of boolean values
passed = array_3[filt]

print(filt)
print(passed)

filt_1 = (array_3>=5) | (array_3<=15) #using | to form an array of boolean values

passed = array_3[filt_1]




