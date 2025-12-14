from Functions import readFile
from TreeSkirt import TreeSkirt

presentDefinitions, treeDefinitions = readFile('exampleInput.txt')
testIndex = 0


tDef = treeDefinitions[testIndex]

print(presentDefinitions)
print(tDef)
nRows = tDef[0][1]
nCols = tDef[0][0]

print(f"Tree has {nRows} rows and {nCols} cols")

# create the tree skirt
treeSkirt = TreeSkirt(nRows, nCols)

# initialise with the present requirement for this tree skirt
for pIdx, pDef in enumerate(presentDefinitions):
    treeSkirt.addPresent(pDef, tDef[1][pIdx])

canFit = treeSkirt.tryInsert(treeSkirt.skirt, 4, 0, 0, 0, [0, 0, 0, 0, 0, 0], 0)

print(f"{'Can fit' if canFit else 'Can\'t fit'}")