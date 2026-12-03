import numpy as np

scalar = np.array(5)
vector = np.array([1, 2, 3])
matrix = np.array([[1, 2], [3, 4]])
tensor = np.zeros((3, 224, 224))

print(tensor.shape)  # (3, 224, 224)
print(tensor.ndim)   # 3


# dot product

a=np.array([1,2,3])
b=np.array([4,5,6])
dot_product = np.dot(a, b)
# print(dot_product)  # Output: 32

# Matrix multiplication

c=np.array([[1,2],[3,4]])
d=np.array([[5,6],[7,8]])
matrix_product = c @ d
# print(matrix_product)


# Mean Median Population variance standard deviation
data = np.array([2, 4, 6, 8, 10])

print(np.mean(data))
print(np.median(data))
print(np.var(data))
print(np.std(data))



w = 5.0
learning_rate = 0.1

for epoch in range(20):
    loss = w ** 2
    gradient = 2 * w

    w = w - learning_rate * gradient

    print(epoch, w, w ** 2)


A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

similarity = np.dot(A, B) / (
    np.linalg.norm(A) * np.linalg.norm(B)
)

print(similarity)  # 0.9746