from itertools import product

lines = []

with open('04.test2', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]
lines = [''.join(lines)]

colors = ['r', 'o', 'y', 'g', 'b', 'v']

def matches(barcode, instructions) -> bool:
    print(f'instructions: {"".join(instructions)}')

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

total = 0


for barcode in lines:
    print(f'barcode: {barcode}')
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

# Idea: Scan left-to-right, see if repeating substring works with legible
#       colors. If so, check combinations of illegible colors.
