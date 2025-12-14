from Functions import readFile

freshRanges, availableIngredients = readFile('puzzleInput.txt')
totalFresh = 0
for availableID in availableIngredients:
    isFresh = False
    for freshRange in freshRanges:
        if availableID >= freshRange[0] and availableID <= freshRange[1]:
            isFresh = True
            totalFresh += 1
            break
    
    print(f"Ingredient {availableID} is {'fresh' if isFresh else 'spoiled'}")
print('-------------------------------------------------------')
print(f"There are {totalFresh} fresh ingredients")