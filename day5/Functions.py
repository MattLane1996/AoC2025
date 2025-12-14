

def readFile(fName):
    readingFresh = True
    freshRanges = []
    availableIngredients = []
    with open(fName, 'r') as f:
        for line in f.readlines():
            if line.strip() == '':
                readingFresh = False # switch to available ingredients
                continue

            if readingFresh:
                rangeStr = line.strip().split('-')
                freshRanges.append((int(rangeStr[0]), int(rangeStr[1])))
            else:
                # reading available
                availableIngredients.append(int(line.strip()))
    
    return freshRanges, availableIngredients


def inRange(id, range):
    return id >= range[0] and id <= range[1]