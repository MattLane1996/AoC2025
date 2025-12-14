

def readMap(fName):
    output = []
    with open(fName, 'r') as f:
        for line in f:
            lineBool = [1 if x == '@' else 0 for x in line.strip()]
        
            output.append(lineBool)
    return output

def directionalEight():
    return ((-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1))

def paperRollCounter():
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