from Functions import readInput

instructions = readInput('part1input.txt')

def solve(puzzleInput):  
    dir = 'R'
    p1, p2, dial_value = 0, 0, 50
    for i in puzzleInput:
        new_dir, rotation = i[0], int(i[1:])
        if new_dir != dir:
            dial_value = 100 - dial_value
            dir = new_dir
            
        dial_value = (dial_value % 100) + rotation
        if dial_value % 100 == 0: p1 += 1
        p2 += dial_value // 100

    return p1, p2

_, ans = solve(instructions)

print(ans)