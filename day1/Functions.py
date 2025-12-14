import numpy as np

def readInput(fileName: str):
    with open(fileName, 'r') as f:
        content = [x.strip() for x in f.readlines()]
    
    return content

def applyRotation(pos, instruction):
    dir = instruction[0]
    n = int(instruction[1:])
    if dir == 'R':
        pos += n
    else:
        pos -= n
    
    pos = pos % 100
    return pos

def applyRotation_noMod(pos, instruction):
    dir = instruction[0]
    n = int(instruction[1:])
    if dir == 'R':
        pos += n
    else:
        pos -= n
    
    return pos

def zeroCheckMod(pos):
    if pos < 0:
        nZeroPasses = np.ceil(abs(pos/100))
    elif pos > 99:
        nZeroPasses = np.floor(pos/100)
    elif pos % 100 == 0:
        nZeroPasses = 1
    else:
        nZeroPasses = 0

    pos %= 100
    return pos, int(nZeroPasses)