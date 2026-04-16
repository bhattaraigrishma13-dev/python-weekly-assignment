'''
Program: matrix_operations.py
Course: FODS (Question No.4)
Assignment: 4
Description: Takes two matrices as input and performs addition, subtraction, and multiplication with dimension compatibility validation.
'''
import numpy as np

def get_matrix(name):
    rows = int(input(f"Enter number of rows for {name}: "))
    cols = int(input(f"Enter number of columns for {name}: "))
    print(f"Enter elements for {name} (row by row):")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = float(input(f"  [{i}][{j}]: "))
            row.append(val)
        matrix.append(row)
    return np.array(matrix)

print("Matrix A:")
mat_a = get_matrix("Matrix A")

print("\nMatrix B:")
mat_b = get_matrix("Matrix B")

print("\nMatrix A:")
print(mat_a)

print("\nMatrix B:")
print(mat_b)

try:
    if mat_a.shape == mat_b.shape:
        print("\n" + "=" * 40)
        print("Matrix Addition:")
        print(mat_a + mat_b)
        
        print("\nMatrix Subtraction (A - B):")
        print(mat_a - mat_b)
        
        print("\nMatrix Multiplication (A * B) - Element-wise:")
        print(mat_a * mat_b)
    else:
        raise ValueError(f"Matrix dimensions incompatible for addition/subtraction. A: {mat_a.shape}, B: {mat_b.shape}")
    
    if mat_a.shape[1] == mat_b.shape[0]:
        print("\nMatrix Dot Product (A @ B):")
        print(np.dot(mat_a, mat_b))
    else:
        raise ValueError(f"Matrix dimensions incompatible for dot product. A: {mat_a.shape}, B: {mat_b.shape}")
    
except ValueError as e:
    print(f"\nException: {e}")