import numpy as np

# Creating a 1D array
a = np.array([1, 2, 3])
print (a)
# Creating a 2D array
b = np.array([[1, 2], [3, 4]])
print (b)

# Element-wise addition
c = a + np.array([4, 5, 6])
print(c)
# Matrix multiplication
d = np.dot(b, np.array([[5, 6], [7, 8]]))
print (d)