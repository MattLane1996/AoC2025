from Functions import readFile, checkRange

idRanges = readFile('puzzleInput.txt', asInt=True)
print(idRanges)


sumInvalid = 0
for idRange in idRanges:
    newInvalids = checkRange(idRange)
    if len(newInvalids) == 0:
        continue # no invalids to add

    for inv in newInvalids:
        sumInvalid += inv

print(sumInvalid)