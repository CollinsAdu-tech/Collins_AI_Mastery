#Learning mathematical operations and broadcasting on numpy arrays

import numpy as np 

numbers = np.array([[4,5,6],[7,8,9],[2,3,4]])

print(numbers + 2) #Performing Mathematical operations on the array

print(f"Be happy Your scores has been increased by 50% : {numbers * 1.5}")


#Learning Broadcasting

upgrade = np.array([[2],[3],[4]]) #creating a 3 role, one column array
upgrade_1 = np.array([2,3,4]) #creating a 1 role array with three columns

new_numbers = numbers + upgrade 
new_numbers_1 = numbers + upgrade_1

print(f"Upgraded arrays: {new_numbers}")
print(f"upgraded arrays: {new_numbers_1}")



