from Functions import readFile, writeTimelines
import time

startTime = time.time()
splitterMap, beamMap = readFile('puzzleInput.txt')

mapHeight = len(splitterMap)
mapWidth = len(splitterMap[0])

for sourceLineIdx in range(mapHeight - 1):
    for posIdx, beamVal in enumerate(beamMap[sourceLineIdx]):
        if beamVal == 0:
            continue # no beam here

        if splitterMap[sourceLineIdx + 1][posIdx]:
            # hit splitter
            # calc index of left and right beams
            lIdx = posIdx - 1
            rIdx = posIdx + 1

            # If left index is valid, set beam
            if lIdx >= 0:
                beamMap[sourceLineIdx + 1][lIdx] += beamMap[sourceLineIdx][posIdx]
            
            # if right index is valid, set beam
            if rIdx < mapWidth:            
                beamMap[sourceLineIdx + 1][rIdx] += beamMap[sourceLineIdx][posIdx]
        else:
            # no split, regular transmission
            beamMap[sourceLineIdx + 1][posIdx] += beamMap[sourceLineIdx][posIdx]

nTimelines = sum(beamMap[-1])
endTime = time.time()
writeTimelines(splitterMap, beamMap)
print(nTimelines)
print(f"Completed in {round((endTime - startTime)*1000, 2)} milliseconds")
