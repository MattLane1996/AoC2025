

def readFile(fName):
    with open(fName, 'r') as f:
        lines = [x.strip() for x in f.readlines()]
    
    startIdx = lines[0].index('S')
    mapWidth = len(lines[0])
    mapHeight = len(lines)
    splitterMap = []
    beamMap = []

    for lineIdx in range(1, mapHeight):
        splitterMap.append([0 if char == '.' else 1 for char in lines[lineIdx]])
        beamMap.append([0] * mapWidth)
    
    beamMap[0][startIdx] = 1
    return splitterMap, beamMap
                   
def writeTimelines(splitterMap, timelinesMap):
    mapHeight = len(splitterMap)
    mapWidth = len(splitterMap[0])
    with open('timelines.txt', 'w') as f:
        for rowIdx in range(mapHeight):
            rowContent = []
            for colIdx in range(mapWidth):
                if splitterMap[rowIdx][colIdx]:
                    rowContent.append('^')
                elif timelinesMap[rowIdx][colIdx] > 0:
                    rowContent.append(timelinesMap[rowIdx][colIdx])
                else:
                    rowContent.append('.')

            rowStr = ''.join([str(x) for x in rowContent]) + '\n'
            f.write(rowStr)