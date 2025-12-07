import numpy as np
point1 = (1, 2)
point2 = (4, 6)
distance = np.sum(np.abs(np.array(point1) - np.array(point2)))
print("Manhattan Distance:", distance)
