import numpy as np
a = np.array([
    [1,2,3],
    [4,5,6]
])

print("Shape =", a.shape)
# (2,3)

print("Size =", a.size)
# 6

print("Dimensions =", a.ndim)
# 2

print("Datatype =", a.dtype)
# int64

a = a.astype(float)

print("New Datatype =", a.dtype)
# float64