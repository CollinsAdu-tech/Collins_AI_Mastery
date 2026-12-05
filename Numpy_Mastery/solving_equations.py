#So in this program we are coming to crate a small program that solve for all system of equations.
0
import numpy as np
import re

eqn1 = input("Enter the first equation: ")

letters =[]

print(eqn1)

for chr in eqn1: 
    if chr.isalpha():
        letters.append(chr)
        

def equation_extractor(equation):
    pattern = r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)'
    numbers = re.findall(pattern,equation)
    results = [float(number) for number in numbers]
    return results

eqn1 = equation_extractor(eqn1)

mat_list = [eqn1]


num_eqns = range(len(letters)-1)

for i in num_eqns:
    eqn_left = input(f"Enter the equation {i+2} here: ")
    eqn_left = equation_extractor(eqn_left)
    mat_list.append(eqn_left)

matrix = np.array(mat_list)

print(matrix)

row = matrix.shape[0]
column = matrix.shape[1]

row_indeces = range(row)
column_indeces = range(column)

for i in row_indeces:
    for j in column_indeces:
        if i == j:
            print(i,j)
            for a in row_indeces:
                if a < i or a > i:
                    row_r = matrix[a]-((matrix[a,j])/(matrix[i,j])*matrix[i])
                    matrix[a] = row_r
                    matrix[i] = matrix[i]/(matrix[i,j])
                    print(matrix)


for let , i in zip(letters,row_indeces):
    print(f"{let}_value is {matrix[i,column-1]}")


