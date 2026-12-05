import numpy as np

#SO coding reduced row echilom form

print(" -  -  - Collins equations solver -  -  -  -")
print("- - - ax1 + by1 + cz1 = d1 - - - -")
print("- - - ax2 + by2 + cz2 = d2 - - - -")
print("- - - ax3 + by3 + cz3 = d3 - - - -")


#Lets first turn it into an augmented form matrix
#Lets name the matrix A

a1 = int(input("Enter the coefficient of x1:"))
b1 = int(input("Enter the coefficient of y1:"))
c1 = int(input("Enter the coefficient of z1:"))
d1 = int(input("Enter the constant term d1: "))

a2  = int(input("Enter the coefficient of x2:"))
b2  = int(input("Enter the coefficient of y2:"))
c2  = int(input("Enter the coefficient of z2:"))
d2 = int(input("Enter the constant term d2: "))

a3  = int(input("Enter the coefficient of x3:"))
b3  = int(input("Enter the coefficient of y3:"))
c3  = int(input("Enter the coefficient of z3:"))
d3 = int(input("Enter the constant term d3: "))


A = np.array([[a1,b1,c1,d1],[a2,b2,c2,d2],[a3,b3,c3,d3]],dtype = np.float64)

#Writing the code for the reduction


if np.sign(A[1,0]) == np.sign(A[0,0]):
    row_2 = A[1]-((A[1,0]/A[0,0])*A[0])
else:
    row_2 = A[1]+(np.abs((A[1,0]/A[0,0]))*A[0])

if np.sign(A[2,0]) == np.sign(A[0,0]):
    row_3 = A[2]-((A[2,0]/A[0,0])*A[0])
else:
    row_3 = A[2]+(np.abs((A[2,0]/A[0,0]))*A[0])

print("=== STEP 1 ===")
A[1] = row_2
A[2] = row_3

print("=== First Reduced Matrix ===")
print(A)

if np.sign(A[1,1]) == np.sign(A[2,1]):
    row_3R = A[2]-((A[2,1]/A[1,1])*A[1])
else:
    row_3R = A[2]+(np.abs((A[2,1]/A[1,1]))*A[1])
    

if np.sign(A[1,1]) == np.sign(A[0,1]):
    row_1 = A[0]-((A[0,1]/A[1,1])*A[1])
else:
    row_1 = A[0]+(np.abs((A[0,1]/A[1,1]))*A[1])
    

print("=== STEP 2 ===")
A[0] = row_1
A[2] = row_3R

print("=== Second Reduced Matrix ===")
print(A)


if np.sign(A[2,2]) == np.sign(A[1,2]):
    row_2R = A[1]-((A[1,2]/A[2,2])*A[2])   
else:
    row_2R = A[1]+(np.abs((A[1,2]/A[2,2]))*A[2])
   

if np.sign(A[2,2]) == np.sign(A[0,2]):
    row_1R = A[0]-((A[0,2]/A[2,2])*A[2]) 
else:
    row_1R = A[0]+(np.abs((A[0,2]/A[2,2]))*A[2])
    

print("=== STEP 3 ===")
A[0]= row_1R
A[1] = row_2R
print(A)

print("=== Final Diagonal Matrix ===")
A[0]= A[0]/A[0,0]
A[1]= A[1]/A[1,1]
A[2]= A[2]/A[2,2]

print(A)


x_value = A[0,3]
y_value = A[1,3]
z_value = A[2,3]

print(f"The values are x= {x_value}, y= {y_value}, z = {z_value}")




