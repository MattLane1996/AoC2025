from Functions import readInput, applyRotation_noMod
from copy import deepcopy

instructions = readInput('part1input.txt')
dialPosition = 50
totalZeroPasses = 0

dir = 'R'
dial_value = 50
p2 = 0
p1 = 0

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
        if inst[0] == 'R' or nZeroPasses == 0:
            nZeroPasses += 1
    
    if oldPos == 0 and inst[0] == 'L':
        nZeroPasses -= 1

    old_reddit = deepcopy(dial_value)
    new_dir, rotation = inst[0], int(inst[1:])
    if new_dir != dir:
        dial_value = 100 - dial_value
        dir = new_dir
        
    dial_value = (dial_value % 100) + rotation
    if dial_value % 100 == 0: p1 += 1
    extraClicks_reddit = dial_value // 100
    p2 += dial_value // 100

    #if extraClicks_reddit != nZeroPasses:
    print(f"Me: {oldPos} -> {inst} -> {dialPosition}, {nZeroPasses} extra passes")
    print(f"Re: {old_reddit} -> {inst} -> {dial_value}, {extraClicks_reddit} extra passes")

    
    totalZeroPasses += nZeroPasses

print(totalZeroPasses)
print(p2)