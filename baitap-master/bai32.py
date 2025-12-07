import numpy as np
arr = np.array([1, 2, 3, 4, 5])
np.save("out.npy", arr)
arr_loaded = np.load("out.npy")
print(arr_loaded)
