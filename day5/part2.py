from Functions import readFile, inRange

freshRanges, _ = readFile('puzzleInput.txt')

nRanges = len(freshRanges)
idx = 0

while idx < nRanges:
    startAlreadyCovered = False
    endAlreadyCovered = False

    # these bracket the unique range, and are adjusted as non-unique portions are removed
    newStart = freshRanges[idx][0]
    newEnd = freshRanges[idx][1]
    for prevIdx in range(0, nRanges):
        if prevIdx == idx:
            continue # dont compare to self

        # check if start is covered by range
        if inRange(newStart, freshRanges[prevIdx]):
            startAlreadyCovered = True
            newStart = max(newStart, freshRanges[prevIdx][1]+1)
        
        # check if end is covered by range
        if inRange(newEnd, freshRanges[prevIdx]):
            endAlreadyCovered = True
            newEnd = min(newEnd, freshRanges[prevIdx][0]-1)

    # if start or end have been modified, adjust it in freshRanges
    # if end < start, then the range has been eliminated. Set to (0, 0)
    if not (startAlreadyCovered or endAlreadyCovered):
        idx += 1
        continue # neither were overlapping another range

    if newEnd < newStart:
        freshRanges[idx] = (0, 0) # "delete" this range
        idx += 1
        continue
    
    # else, modify the range...
    freshRanges[idx] = (newStart, newEnd)
    idx = 0 # restart in case of new overlaps


# post process the ranges
totalFreshID = 0
for fresh in freshRanges:
    if fresh[0] == 0 or fresh[1] == 0:
        print("Range eliminated")
    else:
        totalFreshID += (fresh[1] - fresh[0] + 1)

# 352716206375582 is too high
if totalFreshID >= 352716206375582:
    print(f"{totalFreshID}, but it's too high")
else:
    print(totalFreshID)