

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
    
    for divisor in range(2, nChar+1):
        isInvalid = True # assume true
        if nChar % divisor != 0:
            continue # not a valid divisor
        blockLen = int(nChar / divisor)
        for idx in range(divisor-1):
            idxOffset = idx * blockLen
            firstPart = idStr[idxOffset:(idxOffset+blockLen)]
            if (idx+blockLen+1) >= len(idStr):
                secondPart = idStr[(idxOffset+blockLen):]
            else:
                secondPart = idStr[(idxOffset+blockLen):(idxOffset+blockLen*2)]

            if firstPart != secondPart:
                isInvalid = False
                break
        if isInvalid:
            return True
        # else continue to the next divisor to check for invalidity
    # no divisors prove invalidity
    return False
