

def readFile(fName):
    with open(fName, 'r') as f:
        lines = [x.strip() for x in f.readlines()]
    
    presentDefinitions = []
    presentShape = []
    for lineIdx, text in enumerate(lines):
        if text == '':
            presentDefinitions.append(presentShape)
            presentShape = []
            continue
        elif 'x' in text:
            break # start of required trees
        elif ':' in text:
            # new index
            continue
        presentShape.append([1 if char == '#' else 0 for char in text])
    
    # only need lines with tree definitions now
    lines = lines[lineIdx:]
    
    # now work out tree requirements
    treeDefinitions = []
    for text in lines:
        treeSizeText, presentRequirementText = text.split(':')
        treeSize = [int(x) for x in treeSizeText.strip().split('x')]
        presentReqs = [int(x) for x in presentRequirementText.strip().split(' ')]
        treeDefinitions.append((treeSize, presentReqs))

    return presentDefinitions, treeDefinitions
        

if __name__ == "__main__":
    readFile('exampleInput.txt')