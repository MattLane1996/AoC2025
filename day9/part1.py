from Functions import *

coords = readFile('puzzleInput.txt')

nCoords = len(coords)
largestArea = 0
for fromID in range(nCoords):
    for toID in range(nCoords):
        if fromID == toID:
            continue # dont check same
        
        area = calcArea(coords[fromID], coords[toID])

        if area > largestArea:
            largestArea = area

print(f"The largest area is {largestArea}")