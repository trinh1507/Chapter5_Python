import numpy as np
arr = np.array([1, 2, 3, 4, 5])
np.savetxt("out.txt", arr)
arr_loaded = np.loadtxt("out.txt")
print(arr_loaded)
