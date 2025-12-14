
def checkLine(line):
    areaDef, presentDef = [x.strip() for x in line.split(':')]
    areaAvaialble = int(areaDef.split('x')[0]) * int(areaDef.split('x')[1])

    presentsRequired = [int(x) for x in presentDef.split(' ')]

    return sum(presentsRequired) * 9 <= areaAvaialble

with open('puzzleInput.txt', 'r') as f:
    lines = [x.strip() for x in f.readlines()]

passingTrees = 0
for line in lines:
    if 'x' in line:
        if checkLine(line):
            passingTrees += 1

print(f"There are {passingTrees} passing trees")