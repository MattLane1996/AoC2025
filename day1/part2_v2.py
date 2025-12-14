from Functions import readInput, applyRotation_noMod
from copy import deepcopy

instructions = readInput('part1input.txt')
#instructions = ['L849']
dialPosition = 50
totalZeroPasses = 0

for inst in instructions:
    oldPos = deepcopy(dialPosition)
    dialPosition = applyRotation_noMod(dialPosition, inst)
    nZeroPasses = 0

    while dialPosition > 99:
        dialPosition -= 100
        nZeroPasses += 1
    
    while dialPosition < 0:
        dialPosition += 100
        nZeroPasses += 1
    
    if dialPosition == 0: # and nZeroPasses == 0:
        nZeroPasses += 1
    
    print(f"{oldPos} -> {inst} -> {dialPosition}, {nZeroPasses} extra passes")
    if oldPos == 0 and inst[0] == 'L':
        nZeroPasses -= 1

    
    totalZeroPasses += nZeroPasses

print(totalZeroPasses)