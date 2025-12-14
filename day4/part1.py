from Functions import readMap, directionalEight

paperMap = readMap('puzzleInput.txt')

nRows = len(paperMap)
nCols = len(paperMap[0])
directionTup = directionalEight()

adjacentCountMap = [[0 for _ in range(nCols)] for _ in range(nRows)]
isFreeMap = [[0 for _ in range(nCols)] for _ in range(nRows)]
freePaperLocations = 0

for rr in range(nRows):
    for cc in range(nCols):
        adjacentCounts = 0
        for dd in directionTup:
            rNew = rr + dd[0]
            cNew = cc + dd[1]
            if rNew < 0 or cNew < 0 or rNew >= nRows or cNew >= nCols:
                continue # out of array bounds

            adjacentCountMap[rr][cc] += paperMap[rNew][cNew]
            adjacentCounts += paperMap[rNew][cNew]
    
        if adjacentCounts < 4 and paperMap[rr][cc] == 1:
            isFreeMap[rr][cc] += 1
            freePaperLocations += 1

print(freePaperLocations)