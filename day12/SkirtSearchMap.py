import functools

@functools.cache
def generateSearchOffsets(rMin = 0, cMin = 0, rMax = 4, cMax = 4):
    searchOffsets = []
    for r in range(rMin, rMax):
        for c in range(cMin, cMax):
            searchOffsets.append((r, c))

    searchOffsets = sorted(searchOffsets, key = lambda x: x[0] + x[1])

    return searchOffsets

if __name__ == "__main__":
    import time
    n = 4
    start1 = time.time()
    searchOffsets = generateSearchOffsets(rMax = n, cMax = n)
    end1 = time.time()
    searchOffsets = generateSearchOffsets(rMax = n, cMax = n)
    end2 = time.time()
    
    time1 = (end1 - start1) * 1e6
    time2 = (end2 - end1) * 1e6

    print(searchOffsets)
    print(f"Time 2 was {time1 - time2}us faster, after t1 took {round(time1, 2)}us")
    