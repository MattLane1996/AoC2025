from Functions import *
import matplotlib.pyplot as plt

coords = readFile('puzzleInput.txt')

xCoords = [x[0] for x in coords]
yCoords = [x[1] for x in coords]

plt.plot(xCoords, yCoords, marker='o', linestyle='--')

plt.show()