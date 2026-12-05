import numpy as np 

#SO coding reduced row echilom form

print("Soleve the do")
print("2x + 2y + z = 10")
print("x - 3y + 4z = 0")
print("3x - y + 6z = 12")


#Lets first turn it into an augmented form matrix
#Lets name the matrix A

A = np.array([[2,2,1,10],[1,-3,4,0],[3,-1,6,12]],dtype = np.float64)

#Writing the code for the reduction


if np.sign(A[1,0]) == np.sign(A[0,0]):
    row_2 = A[1]-((A[1,0]/A[0,0])*A[0])
    print(row_2)
else:
    row_2 = A[1]+(np.abs((A[1,0]/A[0,0]))*A[0])
    print(row_2)

if np.sign(A[2,0]) == np.sign(A[0,0]):
    row_3 = A[2]-((A[2,0]/A[0,0])*A[0])
    print(row_3)
else:
    row_3 = A[2]+(np.abs((A[2,0]/A[0,0]))*A[0])
    print(row_3)

A[1] = row_2
A[2] = row_3

print(A)

if np.sign(A[1,1]) == np.sign(A[2,1]):
    row_3R = A[2]-((A[2,1]/A[1,1])*A[1])
    print(row_3R)
else:
    row_3R = A[2]+(np.abs((A[2,1]/A[1,1]))*A[1])
    print(row_3R)

if np.sign(A[1,1]) == np.sign(A[0,1]):
    row_1 = A[0]-((A[0,1]/A[1,1])*A[1])
    print(row_1)
else:
    row_1 = A[0]+(np.abs((A[0,1]/A[1,1]))*A[1])
    print(row_1)

A[0] = row_1
A[2] = row_3R

print(A)


if np.sign(A[2,2]) == np.sign(A[1,2]):
    row_2R = A[1]-((A[1,2]/A[2,2])*A[2])
    print(row_2R)
else:
    row_2R = A[1]+(np.abs((A[1,2]/A[2,2]))*A[2])
    print(row_2R)

if np.sign(A[2,2]) == np.sign(A[0,2]):
    row_1R = A[0]-((A[0,2]/A[2,2])*A[2])
    print(row_1R)
else:
    row_1R = A[0]+(np.abs((A[0,2]/A[2,2]))*A[2])
    print(row_1R)

A[0]= row_1R
A[1] = row_2R

print(A)+

x_value = (A[0,3]/A[0,0])
y_value = (A[1,3]/A[1,1])
z_value = (A[2,3]/A[2,2])

print(f"the values are x= {x_value}, y= {y_value}, z = {z_value}")



