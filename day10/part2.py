from Functions import *
from copy import deepcopy

machineDefinitions = readFile('puzzleInput.txt')
nPressList = []

for machine in machineDefinitions:
    targetState, wiringMatrix, joltage = parseInput(machine)
    nLights = wiringMatrix.shape[0]
    nButtons = wiringMatrix.shape[1]

    metJoltageReq = False
    maxIndividualButtonPresses = 1
    while not metJoltageReq:

        allPotentialButtonCombinations = allComboButtonPresses(nButtons, maxPresses = maxIndividualButtonPresses)
        minPresses = nButtons * maxIndividualButtonPresses

        for buttonSpec in allPotentialButtonCombinations:
            if testButtonPresses2(wiringMatrix, buttonSpec, joltage):
                metJoltageReq = True
                minPresses = min(sum(buttonSpec), minPresses)

        if metJoltageReq:
            print(f"Machine {machine} has min presses {minPresses}")
            nPressList.append(minPresses)
        else:
            maxIndividualButtonPresses += 1
            print(maxIndividualButtonPresses)

print(f"Sum of min presses is {sum(nPressList)}")