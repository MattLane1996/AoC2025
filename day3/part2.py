from Functions import readFile

#batteryBankList = readFile('exampleInput.txt')
batteryBankList = readFile('puzzleInput.txt')

totalJoltage = 0
nCells = 12

for battBank in batteryBankList:
    battJoltage = 0
    startIdx = 0 # the first idx from which another cell may appear
    for cellIdx in range(nCells - 1, -1, -1):
        if cellIdx == 0:
            cellJoltage = max(battBank[(startIdx):])
        else:
            cellJoltage = max(battBank[(startIdx):(-1 * cellIdx)])
        
        battJoltage += (10**cellIdx) * cellJoltage
        startIdx = battBank[startIdx:].index(cellJoltage) + 1 + startIdx# the first idx from which another cell may appear
    
    print(battJoltage)
    totalJoltage += battJoltage

print(totalJoltage)
