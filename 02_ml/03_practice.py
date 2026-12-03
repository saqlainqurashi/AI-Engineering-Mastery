import numpy as np


# Calculate the dot product of [2,3,4] and [5,6,7].


a = np.array([2,3,4])
b = np.array([5,6,7])
dot=np.dot(a,b)


# Multiply a 2×3 matrix by a 3×2 matrix manually and using NumPy.

c=np.array([[1,2,3],[4,5,6]])
d=np.array([[7,8],[9,10],[11,12]])
e=c@d
print(e)


# Calculate mean, variance and standard deviation of [5,10,15,20,25].

f = np.array([5,10,15,20,25])
mean = np.mean(f)
variance = np.var(f)
std_dev = np.std(f)




