from Functions2 import checkID

idTests = [1212, 11, 999, 998, 123124, 1188511885, 222222, 446446, 2121212121]
shouldBeInvalid = [1, 1, 1, 0, 0, 1, 1, 1, 1]

for id, expected in zip(idTests, shouldBeInvalid):
    isInvalid = checkID(id)
    if isInvalid == expected:
        print(f"Correct for {id} being {'invalid' if isInvalid else 'valid'}")
    else:
        print(f"FAILED for {id} being {'invalid' if isInvalid else 'valid'}")