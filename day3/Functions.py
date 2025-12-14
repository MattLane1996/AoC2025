

def readFile(fName):
    output = []
    with open(fName, 'r') as f:
        for line in f.readlines():
            lineContent = [int(x) for x in line.strip()]
            output.append(lineContent)
    
    return output