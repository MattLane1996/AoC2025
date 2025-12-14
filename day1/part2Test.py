from StateEvaluator import evalState, evalInstruction

# basic test cases
# instructions =   ['L50', 'R50', 'L25', 'R25', 'L25', 'R25', 'R25', 'L25']
# startPositions = [25, 75, 0, 75, 25, 25, 25, 75]
# looped test cases
instructions =   ['L150', 'R250', 'L625', 'R325', 'L425', 'R725', 'R825', 'L925']
startPositions = [25, 75, 0, 75, 25, 25, 25, 75]
nZeroPasses = 0

for inst, dialPosition in zip(instructions, startPositions):
    print(f"Evaluationg {inst} starting from {dialPosition}")
    dialPosition, zeroPasses = evalInstruction(inst, dialPosition)

    print(f"Result is {dialPosition} with {zeroPasses} passes")
    print("--------------------------------------------------")