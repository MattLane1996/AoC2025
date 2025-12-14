from MathFunctions import *

def readFile(fName):
    with open(fName, 'r') as f:
        content = [line.strip() for line in f.readlines()]

    numericContent = [[int(x) for x in line.split(',')] for line in content]

    return numericContent

def createDistanceMap(coords):
    nCoords = len(coords)
    distanceMatrix = [[0 for _ in range(nCoords)] for _ in range(nCoords)]
    distanceVector = [0] * (nCoords**2) # to store distances for sorting
    
    linearIdx = 0
    for fromIdx in range(nCoords):
        for toIdx in range(nCoords):
            # if fromIdx == toIdx:
            #     # same coord, ignore
            #     linearIdx += 1
            #     continue
            dist = calcL2(coords[fromIdx], coords[toIdx])
            #distanceMatrix[fromIdx][toIdx] = dist
            distanceVector[linearIdx] = (dist, fromIdx, toIdx)
            linearIdx += 1
    
    return distanceMatrix, distanceVector