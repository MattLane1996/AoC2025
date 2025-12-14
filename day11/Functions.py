import functools

deviceMap = {}

def readFile(fName):
    global deviceMap
    with open(fName, 'r') as f:
        lines = [x.strip() for x in f.readlines()]
    
    deviceMap = {}
    for line in lines:
        key, outputs = line.split(':')
        deviceMap[key] = [o.strip() for o in outputs.strip().split(' ')]

    return deviceMap

@functools.cache
def traverseLink(key):
    global deviceMap
    if deviceMap[key] == ['out']:
        return 1 # found the exit!
    
    nextKeys = deviceMap[key]

    nPaths = 0
    for outKey in nextKeys:
        #apparently 'you' is a valid key!
        # if outKey == 'you':
        #     continue # not a valid key
        # else:
        nPaths += traverseLink(outKey)
    
    return nPaths

@functools.cache
def traverseLink_withComponents(key, hasDAC, hasFFT):
    global deviceMap
    hasDAC = hasDAC or (key == 'dac')
    hasFFT = hasFFT or (key == 'fft')

    if deviceMap[key] == ['out']:
        if hasDAC and hasFFT:
            return 1
        else:
            return 0 # exit, but no fft or no dac
    
    nextKeys = deviceMap[key]

    nPaths = 0
    for outKey in nextKeys:
        #apparently 'you' is a valid key!
        # if outKey == 'you':
        #     continue # not a valid key
        # else:
        newPaths = traverseLink_withComponents(outKey, hasDAC, hasFFT)
        
        #if hasDAC and hasFFT:
            # can only count new paths that have both of these
        nPaths += newPaths

    
    return nPaths

# @functools.cache
# def traverseLink_withComponents(key, hasDAC, hasFFT):
#     global deviceMap
#     hasDAC = hasDAC or (key == 'dac')
#     hasFFT = hasFFT or (key == 'fft')

#     if deviceMap[key] == ['out']:
#         if hasDAC and hasFFT:
#             return 1, hasDAC, hasFFT
#         else:
#             return 0, hasDAC, hasFFT # found the exit!
    
#     nextKeys = deviceMap[key]

#     nPaths = 0
#     for outKey in nextKeys:
#         #apparently 'you' is a valid key!
#         # if outKey == 'you':
#         #     continue # not a valid key
#         # else:
#         newPaths, pathHasDAC, pathHasFFT = traverseLink_withComponents(outKey, hasDAC, hasFFT)
#         hasDAC = hasDAC or pathHasDAC
#         hasFFT = hasFFT or pathHasFFT
        
#         #if hasDAC and hasFFT:
#             # can only count new paths that have both of these
#         nPaths += newPaths

    
#     return nPaths, hasDAC, hasFFT