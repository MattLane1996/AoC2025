

def readFile(fName):
    with open(fName, 'r') as f:
        content = [line.strip() for line in f.readlines()]

    numericContent = [[int(x) for x in line.split(',')] for line in content]

    return numericContent

def calcArea(p1, p2):
    x = abs(p1[0] - p2[0]) + 1
    y = abs(p1[1] - p2[1]) + 1
    return x * y

def createRugMap(coords):
    maxY = max([x[1] for x in coords])
    maxX = max([x[0] for x in coords])

    validTileMap = [[0 for _ in range(maxX)] for _ in range(maxY)]

    for rr in range(maxY):
        inRug = False
        for cc in range(maxX):
            if [cc, rr] in coords:
                if inRug:
                    validTileMap[rr][cc] = 1
                    inRug = False
                else:
                    validTileMap[rr][cc] = 1
                    inRug = True
            elif inRug:
                validTileMap[rr][cc] = 1
    
    return validTileMap



def validateArea_blank(c1, c2, rugMap):
    pass

def validateArea(c1, c2, coords):
    # establish bounds
    minX = min(c1[0], c2[0])
    maxX = max(c1[0], c2[0])    
    minY = min(c1[1], c2[1])
    maxY = max(c1[1], c2[1])
    
    
    for cTest in coords:
        xTest = cTest[0]
        yTest = cTest[1]
        if xTest > minX and xTest < maxX and yTest > minY and yTest < maxY:
            return False # concave rug
        
    # never returned due to concave rug, must therefore be whole
    return True

def getMaxRug(coords):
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
    return largestArea