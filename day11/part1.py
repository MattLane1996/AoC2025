from Functions import *

readFile('puzzleInput.txt')

totalPaths = traverseLink('you')

print(f"There are {totalPaths} total paths") # 710 is too low