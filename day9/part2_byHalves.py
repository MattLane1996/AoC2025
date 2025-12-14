from Functions import *

coords = readFile('puzzleInput.txt')

# upper half is y >= 50072
# lower half is y <= 48704

upperHalfCoords = [C for C in coords if C[1] >= 50072]
lowerHalfCoords = [C for C in coords if C[1] <= 48704]

largestUpper = getMaxRug(upperHalfCoords)
largestLower = getMaxRug(lowerHalfCoords)

print(f"Largest upper = {largestUpper}")
print(f"Largest lower = {largestLower}")

print(f"Largest overall = {max(largestLower, largestUpper)}")