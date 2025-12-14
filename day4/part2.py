from itertools import product
from Functions import readMap, directionalEight
import time

paperMap = readMap('puzzleInput.txt')

startTime = time.time()

nRows = len(paperMap)
nCols = len(paperMap[0])
directionTup = directionalEight()

isFreeMap = [[0 for _ in range(nCols)] for _ in range(nRows)]
freePaperLocations = 0

allIndices = tuple(product([r for r in range(nRows)], [c for c in range(nCols)]))
nIndices = len(allIndices)
idx = 0
while idx < nIndices:
    rr = allIndices[idx][0]
    cc = allIndices[idx][1]

    adjacentCounts = 0
    for dd in directionTup:
        rNew = rr + dd[0]
        cNew = cc + dd[1]
        if rNew < 0 or cNew < 0 or rNew >= nRows or cNew >= nCols:
            continue # out of array bounds

        adjacentCounts += paperMap[rNew][cNew]

    if adjacentCounts < 4 and paperMap[rr][cc] == 1:
        # remove a paper roll at rr, cc and reset
        freePaperLocations += 1
        paperMap[rr][cc] = 0
        isFreeMap[rr][cc] = freePaperLocations
        print(f"Reset at idx {idx}")
        idx = max(0, idx - nCols - 5)
    else:
        idx += 1 # don't reset

endTime = time.time()
print(f"Completed in {round((endTime - startTime), 2)} seconds")
print(freePaperLocations)