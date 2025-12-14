

def readFile(fName, nNumeric = 4):
    numericEntries = []
    with open(fName, 'r') as f:
        fileContent = [line.strip() for line in f.readlines()]
    
    for lineIdx in range(nNumeric):
        line = fileContent[lineIdx].split(' ')
        numericLine = []
        for x in line:
            if x.strip() == '':
                continue
            numericLine.append(int(x.strip()))
        numericEntries.append(numericLine)

    # transpose the numeric entries lsit
    transposedEntries = [list(row) for row in zip(*numericEntries)]

    operations = [x for x in fileContent[-1].split(' ') if x != '' ]

    return transposedEntries, operations

