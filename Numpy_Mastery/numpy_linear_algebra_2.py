import numpy as np

matrix = np.array([[5,6,4],[6,9,7],[8,4,6]])
matrix_2 = np.array([[4,9,10],[8,7,16],[9,5,6]])

print(matrix)
print(matrix_2)


#Addition of Matrix 

new_matrix = matrix + matrix_2

print("===========================")
print(f"Addition: {new_matrix}")

#subtraction of two matrices

n_matrix = matrix - matrix_2

print("=========================")
print(n_matrix)

'''
Multiplication of two matrices is quite different from the mornal multiplicatonbut it is done in two ways and they are:
1. Using the @ inplace of the * to multiply
2. Using the numpy function np.matmul()

'''

#Using the first method

multy = matrix @ matrix_2

print("==============")
print(multy)

#Using the second method

multy_1 = np.matmul(matrix, matrix_2)

print("===============")
print(multy_1)

#Now we are goint to check if the two solutions are the same
if np.array_equal(multy,multy_1):
    print("The multiple of the matrix using @ and np.matmul() are the same")
else:
    print("They are not equal")


#Now let's dive into finding the transpose of a matrix 

matrix_trans = matrix.T

print("=================")
print(matrix_trans)








