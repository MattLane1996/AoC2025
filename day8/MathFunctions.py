

def calcL2(p1, p2):
    x = p1[0] - p2[0]
    y = p1[1] - p2[1]
    z = p1[2] - p2[2]

    return ((x**2) + (y**2) + (z**2)) ** 0.5

def calcL1(p1, p2):
    x = p1[0] - p2[0]
    y = p1[1] - p2[1]
    z = p1[2] - p2[2]
    return abs(x) + abs(y) + abs(z)