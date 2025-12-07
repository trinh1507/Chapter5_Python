import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
arr_inserted = np.insert(arr, 0, [10, 10, 10], axis=0)
print(arr_inserted)
