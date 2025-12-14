import numpy as np
import itertools


def parseTarget(targetText):
    targets = np.transpose(\
                np.array(\
                    [0 if char == '.' else 1 for char in targetText]\
                )\
            )
    nTargets = targets.size
    return targets, nTargets

def parseSquigle(squigleText):
    targets = np.transpose(\
                np.array(\
                    [int(char) for char in squigleText.split(',')]\
                )\
            )
    return targets

def parseButtons(text, nLights):
    buttonDefs = text.split(' ')
    nButtons = len(buttonDefs)
    buttonMaps = [[int(x) for x in b[1:-1].split(',')]\
                   for b in buttonDefs]
    
    wiringMatrix = np.zeros((nLights, nButtons))

    for buttonIdx, button in enumerate(buttonMaps):
        for lightIdx in range(nLights):
            if lightIdx in button:
                wiringMatrix[lightIdx, buttonIdx] = 1
    
    return wiringMatrix

def parseInput(line):
    # parse target state
    openSquare = line.index('[')
    closeSquare = line.index(']')
    targetState, nTargets = parseTarget(line[(openSquare+1):closeSquare])

    # parse joltage
    openSquigle = line.index('{')
    closeSquigle = line.index('}')
    joltage = parseSquigle(line[(openSquigle+1):closeSquigle])

    remainingText = line[(closeSquare+1):openSquigle].strip()

    # parse buttons
    buttonMatrix = parseButtons(remainingText, nTargets)

    return targetState, buttonMatrix, joltage

def readFile(fName):
    with open(fName, 'r') as f:
        content = [line.strip() for line in f]
    
    return content

def allComboButtonPresses(nButtons, maxPresses = 1):
    comboLists = [[n for n in range(maxPresses+1)] for _ in range(nButtons)]
    return list(itertools.product(*comboLists))

def testButtonPresses1(wiringMatrix, buttonPressList, targetOutput):
    buttonPressVector = np.transpose(np.array(buttonPressList))
    lightResult = np.matmul(wiringMatrix, buttonPressVector) % 2

    return np.all(lightResult == targetOutput)

def testButtonPresses2(wiringMatrix, buttonPressList, joltageRequirement):
    buttonPressVector = np.transpose(np.array(buttonPressList))
    lightResult = np.matmul(wiringMatrix, buttonPressVector)

    return np.all(lightResult == joltageRequirement)

def linearSolver(wiringMatrix, joltageRequirement, nButtons, nLights):
    buttonSolution = np.linalg.lstsq(wiringMatrix, joltageRequirement)
    
    return buttonSolution
