from Functions import *

coords = readFile('exampleInput.txt')

validTileMap = createRugMap(coords)

print("Done!")


nCoords = len(coords)
largestArea = 0

for fromID in range(nCoords):
    for toID in range(nCoords):
        if fromID == toID:
            continue # dont check same
        
        area = calcArea(coords[fromID], coords[toID])

        if area > largestArea and validateArea(coords[fromID], coords[toID], coords):
            largestArea = area
            maxFromID = fromID
            maxToID = toID

print(f"The largest area is {largestArea} between {coords[maxFromID]} and {coords[maxToID]}")