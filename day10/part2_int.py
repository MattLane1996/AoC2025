from Functions import *
from copy import deepcopy
from IntegerSolver import solveEq

machineDefinitions = readFile('puzzleInput.txt')
nPressList = []

for machine in machineDefinitions:
    targetState, wiringMatrix, joltage = parseInput(machine)
    nLights = wiringMatrix.shape[0]
    nButtons = wiringMatrix.shape[1]

    buttonPresses = solveEq(wiringMatrix, joltage, nButtons, nLights)
    minPresses = int(sum(buttonPresses))

    print(f"Machine {machine} has button presses {buttonPresses}")
    print(f"Resulting in min presses {minPresses}")
    nPressList.append(minPresses)

print(f"Sum of min presses is {sum(nPressList)}")

