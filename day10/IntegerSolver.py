from scipy.optimize import milp, Bounds, LinearConstraint
import numpy as np

def solveEq(wiringMatrix, joltage, nButtons, nLights):
    # bounds on number of button presses, if needed
    #bounds = Bounds([0] * nButtons, [10] * nButtons)
    
    # coefficients of optimisation function
    # this is also the integrality
    c = [1] * nButtons # Minimise sum
    constraints = LinearConstraint(wiringMatrix, joltage, joltage)

    result = milp(c, integrality=c, constraints=constraints)

    return result.x