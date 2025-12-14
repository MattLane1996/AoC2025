from Functions import *
from IntegerSolver import solveEq

machineDefinitions = readFile('exampleInput.txt')
nPressList = []

targetState, wiringMatrix, joltage = parseInput(machineDefinitions[0])
nLights = wiringMatrix.shape[0]
nButtons = wiringMatrix.shape[1]

solveEq(wiringMatrix, joltage, nButtons, nLights)