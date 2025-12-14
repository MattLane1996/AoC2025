from Functions import readFile


splitterMap, beamMap = readFile('puzzleInput.txt')

mapHeight = len(splitterMap)
mapWidth = len(splitterMap[0])
nSplits = 0

for sourceLineIdx in range(mapHeight - 1):
    for posIdx, beamVal in enumerate(beamMap[sourceLineIdx]):
        if beamVal == 0:
            continue # no beam here

        if splitterMap[sourceLineIdx + 1][posIdx]:
            # hit splitter
            nSplits += 1

            # calc index of left and right beams
            lIdx = posIdx - 1
            rIdx = posIdx + 1

            # If left index is valid, set beam
            if lIdx >= 0:
                beamMap[sourceLineIdx + 1][lIdx] = 1
            
            # if right index is valid, set beam
            if rIdx < mapWidth:
                beamMap[sourceLineIdx + 1][rIdx] = 1
        else:
            # no split, regular transmission
            beamMap[sourceLineIdx + 1][posIdx] = 1

print(nSplits)
