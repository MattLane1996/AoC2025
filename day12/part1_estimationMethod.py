from Functions import readFile

presentDefinitions, treeDefinitions = readFile('exampleInput.txt')

tesselationPenalty = 2/12 # a guess

fittingTrees = 0

for tree in treeDefinitions:
    # tree area is tree size width by tree size height
    treeArea = tree[0][0] * tree[0][1]

    presentArea = 0
    for presentIndex in range(len(tree[1])):
        presentCount = tree[1][presentIndex]
        presentArea += presentDefinitions[presentIndex] * presentCount
    
    tesselatedPresentArea = presentArea * (1 + tesselationPenalty)
    print(f"Tree {tree} requires area {tesselatedPresentArea} and has area {treeArea}")
    if tesselatedPresentArea < treeArea:
        fittingTrees += 1

print(f"There are {fittingTrees} trees that fit their presents")