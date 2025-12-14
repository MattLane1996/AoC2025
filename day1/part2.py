from Functions import *
from copy import deepcopy

instructions = readInput('part1input.txt')
#instructions = ['L259']
dialPosition = 50
nZeroPasses = 0

for inst in instructions:
    oldPos = deepcopy(dialPosition)
    dialPosition = applyRotation_noMod(dialPosition, inst)
    dialPosition, zeroPasses = zeroCheckMod(dialPosition)
    if oldPos == 0 and inst[0] == 'L':
        zeroPasses -= 1
    #print(f"{oldPos} -> {inst} -> {dialPosition}, {zeroPasses} extra passes")
    nZeroPasses += zeroPasses

# 6041 too high
# 6038 too high
#5306 too low
print(f"There were {nZeroPasses} zero passes") #5921 not correct