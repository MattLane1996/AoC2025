from Functions2 import readFile, checkRange

idRanges = readFile('puzzleInput.txt', asInt=True)
print(idRanges)


sumInvalid = 0
for idRange in idRanges:
    newInvalids = checkRange(idRange)
    if len(newInvalids) == 0:
        continue # no invalids to add
    
    print(f"ID range {idRange} has invalids {newInvalids}")
    for inv in newInvalids:
        sumInvalid += inv

print(sumInvalid)