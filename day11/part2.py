from Functions import *

readFile('puzzleInput.txt')

totalPaths = traverseLink_withComponents('svr', False, False)

print(f"There are {totalPaths} total paths") # 710 is too low