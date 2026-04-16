'''
Program: numpy_reshape.py
Course: FODS
Assignment: 4 (Question No.3)
Description: Creates an array of random integers, sorts it, and reshapes it into valid matrix dimensions using NumPy.
'''
import numpy as np
arr = np.random.randint(1, 100, 12)
print("Original array:", arr)
sorted_arr = np.sort(arr)
print("Sorted array:", sorted_arr)

matrix = sorted_arr.reshape(3, 4)
print("\nReshaped matrix (3x4):")
print(matrix)