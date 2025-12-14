

def readFile(fName, asInt = False):
    with open(fName, 'r') as f:
        line = f.readline().strip()
    
    idRanges = line.split(',')
    idTuples = []
    for idRange in idRanges:
        idContent = idRange.split('-')
        if asInt:
            id1 = int(idContent[0])
            id2 = int(idContent[1])
        else:
            id1 = idContent[0]
            id2 = idContent[1]
        idTuples.append((id1, id2))
    
    return idTuples

def checkRange(idRange):
    invalidIDs = []
    for id in range(idRange[0], idRange[1]+1):
        isInvalid = checkID(id)
        if isInvalid:
            invalidIDs.append(id)

    return invalidIDs

def checkID(id):
    idStr = str(id)
    nChar = len(idStr)
    if nChar % 2 != 0:
        return False # odd number cant be a duplicate
    firstHalf = idStr[0:int(nChar/2)]
    secondHalf = idStr[int(nChar/2):]

    return firstHalf == secondHalf