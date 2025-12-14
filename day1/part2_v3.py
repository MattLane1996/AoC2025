from Functions import readInput
from StateEvaluator import evalState, evalInstruction

instructions = readInput('part1input.txt')
#instructions = ['L259']
dialPosition = 50
totalZeroPasses = 0

for inst in instructions:
    dialPosition, zeroPasses = evalInstruction(inst, dialPosition)
    totalZeroPasses += zeroPasses

print(totalZeroPasses)
