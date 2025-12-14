import numpy as np
import functools
from SkirtSearchMap import generateSearchOffsets
from copy import deepcopy

class TreeSkirt():
    def __init__(self, rows, cols):
        self.skirt = np.zeros((rows, cols), dtype = np.uint8)
        self.presentShapes = [] # placeholder for list of np arrays representing present shapes
        self.numPresentRequired = []
        self.nRows = rows
        self.nCols = cols
        self.nPresentTypes = 0
        self.presentIdxRange = []
        #self.rotIdxRange = list(range(16)) # four possible rotations to iterate through
        self.searchOffsets = generateSearchOffsets()

    def addPresent(self, presentShape, numberRequired):
        if type(presentShape) is list:
            presentShape = np.array(presentShape, dtype = np.uint8)
        
        # generate all rotations
        rot1 = np.rot90(presentShape)
        rot2 = np.rot90(presentShape, k = 2)
        rot3 = np.rot90(presentShape, k = 3)

        allPresentShapes = [presentShape, rot1, rot2, rot3]
        allPresentShapes += [np.flip(x) for x in allPresentShapes] # flip axis 0
        allPresentShapes += [np.flip(x) for x in allPresentShapes] # flip axis 1 - this now has 16 elements

        # get only the unique shapes
        allPresentShapes = list(np.unique(allPresentShapes, axis = 0))

        # append present shapes
        self.presentShapes.append(allPresentShapes)

        # set the required number of presents to return True
        self.numPresentRequired.append(numberRequired)

        # track number of present types to iterate through
        self.presentIdxRange.append(self.nPresentTypes) # this is to avoid having to do a range() on each recursion, for efficiency
        self.nPresentTypes += 1

    def checkEnoughPresents(self, currentPresentCount):
        for i, p in enumerate(currentPresentCount):
            if p < self.numPresentRequired[i]:
                return False
        
        return True
    
    def tryInsert(self, skirt, presentIndex, rotIndex, rowPos, colPos, presentCountList, depth):
        
        if (rowPos > self.nRows - 3) or (colPos > self.nCols - 3):
            return False # out of bounds
        
        # extract the shape to place
        shapeToPlace = self.presentShapes[presentIndex][rotIndex]

        # test to see if it overlays 
        if np.any(skirt[rowPos:(rowPos+3), colPos:(colPos+3)] + shapeToPlace > 1):
            return False # already taken by another shape
        
        # else insert the shape and increment the number of times it has been placed
        skirt[rowPos:(rowPos+3), colPos:(colPos+3)] += shapeToPlace

        presentCountList[presentIndex] += 1
        #print(sum(presentCountList))

        # now check if present counts meet requirements
        if self.checkEnoughPresents(presentCountList):
            return True # successful insert
        
        # else, keep recursing
        canFitPresents = False # default assumption
        for pIdx in self.presentIdxRange:
            if presentCountList[pIdx] >= self.numPresentRequired[pIdx]:
                continue # dont need to keep adding this present type

            for rIdx in range(len(self.presentShapes[pIdx])):
                for rNext, cNext in self.searchOffsets:
                    canFitPresents = canFitPresents \
                        or self.tryInsert(deepcopy(skirt), pIdx, rIdx, rowPos + rNext, colPos + cNext, deepcopy(presentCountList), depth+1)
                    if canFitPresents:
                        return True # all the evidence we needed to see!
        
        
        # no viable solutions, F in the chat
        return False


        #####################
        # pseudocode
        # for each presentIndex:
        #   for each presentRot:
        #       for rr, cc in searchLookup:
        #           canFitPresents = canFitPresents or tryInsert(presentIndex, presentRot, rr, cc, presentCountList)
        #           if canFitPresents:
        #               return True # already positive result, no need to continue
        # return False
        #####################


    