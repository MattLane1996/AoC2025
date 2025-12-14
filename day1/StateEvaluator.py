def evalInstruction(inst, dialPosition):
    dir = inst[0]
    steps = int(inst[1:])

    # steps due to rotating too far
    extraPasses = steps // 100 # round down
    modSteps = steps % 100 # set steps to a sub-100 number

    if dir == 'R':
        newPos = dialPosition + modSteps
    else:
        newPos = dialPosition - modSteps
    
    dialPosition, statePasses = evalState(dialPosition, newPos)

    return dialPosition, statePasses + extraPasses

def evalState(oldPos, newPos):
    # evaluate number of zero passes and the new pos % 100
    if oldPos == 0:
        # cases 3 and 6
        zeroPasses = 0
    elif oldPos > 0 and newPos < 0:
        # case 1
        zeroPasses = 1
    elif newPos > 99:
        # case 2
        zeroPasses = 1
    elif newPos % 100 == 0:
        # case 4 and 5
        zeroPasses = 1
    else:
        # case 0
        zeroPasses = 0
    
    return newPos % 100, zeroPasses