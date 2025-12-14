from Functions import *

instructions = readInput('part1input.txt')
dialPosition = 50
nZeros = 0

for inst in instructions:
    dialPosition = applyRotation(dialPosition, inst)
    if dialPosition == 0:
        nZeros += 1

print(f"There were {nZeros} zeros")