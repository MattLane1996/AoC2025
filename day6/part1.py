from Functions import readFile

nNumeric = 4
inputs, operations = readFile('puzzleInput.txt', nNumeric = nNumeric)

nInputs = len(inputs)
sumTotal = 0

for inputIdx in range(nInputs):
    inputNumbers = inputs[inputIdx]
    if operations[inputIdx] == '*':
        endValue = inputNumbers[0]
        for valueIdx in range(1, len(inputNumbers)):
            endValue *= inputNumbers[valueIdx]
    else:
        # add
        endValue = inputNumbers[0]
        for valueIdx in range(1, len(inputNumbers)):
            endValue += inputNumbers[valueIdx]

    print(endValue)
    sumTotal += endValue

print(sumTotal)