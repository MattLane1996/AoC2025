import numpy as np

presentShape = np.array([[1, 0, 1], [1, 1, 1], [1, 0, 1]])

rot1 = np.rot90(presentShape)
rot2 = np.rot90(presentShape, k = 2)
rot3 = np.rot90(presentShape, k = 3)

allPresentShapes = [presentShape, rot1, rot2, rot3]
allPresentShapes += [np.flip(x) for x in allPresentShapes] # flip axis 0
allPresentShapes += [np.flip(x) for x in allPresentShapes] # flip axis 1 - this now has 16 elements

#allPresentShapes = np.array(allPresentShapes)

print(f"There are {len(allPresentShapes)} shapes")

uniqueShapes = list(np.unique(allPresentShapes, axis = 0))

print(uniqueShapes)

print(f"There are {len(uniqueShapes)} unique shapes")