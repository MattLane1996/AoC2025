from ReadFunctions import readFile, createDistanceMap
from MathFunctions import *
import time

junctionBoxCoords = readFile('puzzleInput.txt')
matchLimit = 1000
nJunctionBoxes = len(junctionBoxCoords)

startTime = time.time()
distanceMatrix, distanceVector = createDistanceMap(junctionBoxCoords)

sortedDistanceVector = sorted(distanceVector, key = lambda x: x[0])
# the first nJunctionBoxes will be distance to self matches
sortedDistanceVector = sortedDistanceVector[nJunctionBoxes:]

# there are double counts due to reversible connections, so take every second one
sortedDistanceVector = [sortedDistanceVector[secondIdx] for secondIdx in range(0, len(sortedDistanceVector), 2)]

clusterIDs = [0] * nJunctionBoxes
nextClusterID = 1
nMatches = 0

for match in sortedDistanceVector:
    # check if match limit is exceeded
    nMatches += 1
    if nMatches > matchLimit:
        break


    fromID = match[1] # JB from connection
    toID = match[2] # JB to connection

    if clusterIDs[fromID] > 0 or clusterIDs[toID] > 0:
        # already in a circuit
        if clusterIDs[fromID] > 0 and clusterIDs[toID] > 0:
            # deconflict necessary
            setVal = min(clusterIDs[fromID], clusterIDs[toID]) # pick the first cluster to set to
            replcaeVal = max(clusterIDs[fromID], clusterIDs[toID]) # the second cluster is the one being replaced
            
            if setVal == replcaeVal:
                # already in same circuit, no match made!
                #nMatches -= 1 # wrong interpretation. Still counts as a connection, just no change to clusters
                continue

            # Else...
            # Replace all JBs that have clusterID replaceVal, with clusterID setVal
            for replaceIdx in range(nJunctionBoxes):
                if clusterIDs[replaceIdx] == replcaeVal:
                    clusterIDs[replaceIdx] = setVal

        elif clusterIDs[fromID] > 0:
            clusterIDs[toID] = clusterIDs[fromID]
        else:
            clusterIDs[fromID] = clusterIDs[toID]
    else:
        clusterIDs[fromID] = nextClusterID
        clusterIDs[toID] = nextClusterID
        nextClusterID += 1 # next cluster ID for assignment

nClusters = max(clusterIDs)
counts = [0] * nClusters
for countID in range(1, nClusters + 1):
    for checkIdx in range(nJunctionBoxes):
        if clusterIDs[checkIdx] == countID:
            counts[countID - 1] += 1

sortedCounts = sorted(counts)

endProd = sortedCounts[-1]  * sortedCounts[-2] * sortedCounts[-3]


endTime = time.time()

print(clusterIDs)
print(counts)
print(f"Product is {endProd}")

print(f"Completed in {round(endTime - startTime, 2)} seconds")