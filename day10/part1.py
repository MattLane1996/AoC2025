from Functions import *
from copy import deepcopy

machineDefinitions = readFile('puzzleInput.txt')
nPressList = []

for machine in machineDefinitions:
    targetState, wiringMatrix, joltage = parseInput(machine)
    nLights = wiringMatrix.shape[0]
    nButtons = wiringMatrix.shape[1]

    allPotentialButtonCombinations = allComboButtonPresses(nButtons)
    minPresses = deepcopy(nButtons)

    for buttonSpec in allPotentialButtonCombinations:
        if testButtonPresses1(wiringMatrix, buttonSpec, targetState):
            minPresses = min(sum(buttonSpec), minPresses)

    print(f"Machine {machine} has min presses {minPresses}")
    nPressList.append(minPresses)

print(f"Sum of min presses is {sum(nPressList)}")



# to do
# 1. fix button mapping matrix in input parsing
# 2. make check equation that is elementwiseMod(buttonMatrix * pressesVector, 2) == requiredOutput
# 3. make logic to iterate presses vector. must account for cases like [3, 0, 3], can't just do [1, 1, 1], [2, 1, 1], [1, 2, 1], etc
# 3.a. This would be an all combinations of 0:n, with nButtons combinations, incrementing n until a hit is found?

# print(f"Target state = {targetState} with shape {targetState.shape}")

# print(f"Button matrix = {wiringMatrix}") # with shape {buttonMatrix.shape}")

# testPresses = np.transpose(np.array([1, 1, 1, 0, 0, 0]))
# result = np.matmul(wiringMatrix, testPresses) % 2

# meetsTarget = np.all(result == targetState)

