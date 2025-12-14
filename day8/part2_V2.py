from ReadFunctions import readFile, createDistanceMap
from MathFunctions import *
import time

junctionBoxCoords = readFile('puzzleInput.txt')
nJunctionBoxes = len(junctionBoxCoords)

startTime = time.time()
distanceMatrix, distanceVector = createDistanceMap(junctionBoxCoords)

sortedDistanceVector = sorted(distanceVector, key = lambda x: x[0])
# the first nJunctionBoxes will be distance to self matches
sortedDistanceVector = sortedDistanceVector[nJunctionBoxes:]

# there are double counts due to reversible connections, so take every second one
sortedDistanceVector = [sortedDistanceVector[secondIdx] for secondIdx in range(0, len(sortedDistanceVector), 2)]

clusterIDs = [0] * nJunctionBoxes
unclustered = [1] * nJunctionBoxes
nextClusterID = 1
nMatches = 0
nUniqueClusters = 1

for match in sortedDistanceVector:
    # check if match limit is exceeded
    nMatches += 1
    # if nMatches > matchLimit:
    #     break


    fromID = match[1] # JB from connection
    toID = match[2] # JB to connection

    # check last clustering action taking place
    if clusterIDs[fromID] != clusterIDs[toID]:
        # if only 1 unclustered left, and either from or to is unclustered, this is the last match!
        x1 = junctionBoxCoords[fromID][0]
        x2 = junctionBoxCoords[toID][0]
        #1704942337 is too low
        if x1 * x2 <= 1704942337:
            print(f"Product is {x1 * x2} but it is too low")
        else:
            print(f"The product of final X coord connections is {x1 * x2}")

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
            # merging a circuit goes here, so the number of unique circuits goes down one
            nUniqueClusters -= 1
            # Replace all JBs that have clusterID replaceVal, with clusterID setVal
            for replaceIdx in range(nJunctionBoxes):
                if clusterIDs[replaceIdx] == replcaeVal:
                    clusterIDs[replaceIdx] = setVal

        elif clusterIDs[fromID] > 0:
            unclustered[toID] = 0
            clusterIDs[toID] = clusterIDs[fromID]
        else:
            unclustered[fromID] = 0
            clusterIDs[fromID] = clusterIDs[toID]
    else:
        unclustered[fromID] = 0 # its been clustered!
        clusterIDs[fromID] = nextClusterID

        unclustered[toID] = 0
        clusterIDs[toID] = nextClusterID
        nextClusterID += 1 # next cluster ID for assignment
        nUniqueClusters += 1




endTime = time.time()

print(f"Completed in {round(endTime - startTime, 2)} seconds")