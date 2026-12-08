from itertools import product

lines = []

with open('04.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

colors = ['r', 'o', 'y', 'g', 'b', 'v']

def matches(barcode, instructions) -> bool:
    # print(f'instructions: {"".join(instructions)}')

    iPos = 0
    for b in barcode:
        # print(f'b: {b}')
        # print(f'iPos: {iPos}')
        if (b == '?' or b == instructions[iPos]):
            iPos += 1
            if iPos >= len(instructions):
                iPos = 0
            continue
        else:
            return False

    return True

# print(list(chain.from_iterable(permutations(['r', 'o', 'y', 'g', 'b', 'v'], 2))))
total = 0

# lines = ['b??r?rr']

for barcode in lines:
    # print(f'barcode: {barcode}')
    maxLength = len(barcode)
    success = False
    for l in range(1, maxLength):
        for instructions in product(colors, repeat=l):
            instructionsList = list(instructions)
            if matches(barcode, instructionsList):
                print(f'barcode: {barcode}: {instructionsList}, length {len(instructionsList)}')
                total += len(instructionsList)
                success = True
                break
        if success:
            break
    if not success:
        print(f'failed on barcode {barcode}')
        total += len(barcode)

print(total)

# 5953 is too low
# 8589 is too high
