from Functions import readFile

# batteryBankList = readFile('exampleInput.txt')
batteryBankList = readFile('puzzleInput.txt')

totalJoltage = 0

for battBank in batteryBankList:
    maxVal = max(battBank[:-1]) # can't use the last battery as the first value in the joltage rating
    maxIdx = battBank[:-1].index(maxVal)
    secondDigit = max(battBank[(maxIdx+1):])

    joltageRating = maxVal*10 + secondDigit

    totalJoltage += joltageRating

print(totalJoltage)
