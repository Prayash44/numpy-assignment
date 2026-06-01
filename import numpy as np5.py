import numpy as np

# 1D array containing numbers from 1 to 10 in random order
a = np.random.permutation(np.arange(1,11))
print(a)

# 2D array (3,3) containing numbers from 1 to 9 in random order
b = np.random.permutation(np.arange(1,10)).reshape(3,3)
print(b)