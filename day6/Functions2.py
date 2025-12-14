from copy import deepcopy

def convertListToNum(charList):
    nChars = len(charList)
    idx = nChars - 1
    exponentVal = 0
    outputVal = 0
    while idx >= 0:
        if charList[idx] == ' ':
            idx -= 1
            continue # empty
        
        outputVal += int(charList[idx]) * int(10 ** exponentVal)
        exponentVal += 1
        idx -= 1
    return outputVal

def readFile(fName, nNumeric = 4):
    with open(fName, 'r') as f:
        lines = f.readlines()

    #############################################################################
    # Determine the operations to apply. Use these to delimit the operation blocks
    blockDefinitions = [] # a tuple of ('op', nChars)
    nChar = 0
    op = deepcopy(lines[-1][0])
    for char in lines[-1]:
        nChar += 1
        if char != ' ' and nChar > 1:
            # new op found!
            blockDefinitions.append((op, nChar - 1)) # -1 because of whitespace
            op = deepcopy(char)
            nChar = 0
    
    # append final opDef
    blockDefinitions.append((op, nChar+1))
    # fix first block opDef
    blockDefinitions[0] = (blockDefinitions[0][0], blockDefinitions[0][1] - 1)

    #############################################################################
    # now extract the numbers
    globalIdx = 0
    opDefinitions = [] 
    for blockDef in blockDefinitions:
        nChars = blockDef[1]
        opNumbers = []
        for idxOffset in range(nChars): 
            localIdx = globalIdx + idxOffset
            numAsChar = [lines[lineIdx][localIdx] for lineIdx in range(nNumeric)]
            num = convertListToNum(numAsChar)
            opNumbers.append(num)
        
        opDefinitions.append((blockDef[0], opNumbers))
        globalIdx += nChars + 1
        

    return opDefinitions