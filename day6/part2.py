from Functions2 import readFile

opDefinitions = readFile('puzzleInput.txt', nNumeric=4)

outputVal = 0

for op in opDefinitions:
    if op[0] == '*':
        num = op[1][0]
        idx = 1
        while idx < len(op[1]):
            num *= op[1][idx]
            idx += 1
    else:
        num = op[1][0]
        idx = 1
        while idx < len(op[1]):
            num += op[1][idx]
            idx += 1
    
    print(num)
    outputVal += num

print(outputVal)