from itertools import chain, product
from functools import reduce

lines = []

with open('05.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

buttons = [b.replace('[', '').replace(']', '') for b in lines[0].split(' ')]

print(buttons)

type FANCY_BUTTON_TYPES = {
    'APPEND',
    'MULTIPLY',
    'DIVIDE',
    'REPLACE',
    'OCTAL',
    'BACKSPACE'
}

class FancyButton:
    def __init__(self, b: str):
        self.value = None
        self.value2 = None
        if b.isdigit():
            self.type = 'APPEND'
            self.value = int(b)
        elif b[0] == '*':
            self.type = 'MULTIPLY'
            self.value = int(b[1:])
        elif b[0] == '/':
            self.type = 'DIVIDE'
            self.value = int(b[1:])
        elif '->' in b:
            self.type = 'REPLACE'
            self.value = int(b[:1])
            self.value2 = int(b[3:])
        elif b == 'oct':
            self.type = 'OCTAL'
        elif b == 'bksp':
            self.type = 'BACKSPACE'

    def __str__(self):
        if self.value is None and self.value2 is None:
            return self.type
        elif self.value2 is None:
            return f'{self.type} {self.value}'
        else:
            return f'{self.type} {self.value} {self.value2}'

fancyButtons: list[FancyButton] = []

for b in buttons:
    fb = FancyButton(b)
    fancyButtons.append(fb)

# for (i, fb) in enumerate(fancyButtons):
#     print(f'button {i}: {fb}')

# def subset_permutations(lst):
#     return list(chain.from_iterable(product(lst, repeat=r) for r in range(4)))

# combos = subset_permutations(fancyButtons)

numbers = set()

def calculate(currentVal: int, button: FancyButton) -> int:
    if (button.type == 'APPEND'):
        currentVal = int(f'{currentVal}{button.value}')
    elif (button.type == 'MULTIPLY'):
        currentVal *= button.value
    elif (button.type == 'DIVIDE'):
        currentVal //= button.value
    elif (button.type == 'REPLACE'):
        currentVal = int(str(currentVal).replace(str(button.value), str(button.value2)))
    elif (button.type == 'OCTAL'):
        currentVal = int(str(oct(currentVal)[2:]))
    elif (button.type == 'BACKSPACE'):
        currentVal = int(str(currentVal)[:-1] or '0')

    return currentVal

numbers.add(0)

while (True):
    newNumbers = set()

    for n in numbers:
        for b in fancyButtons:
            result = calculate(n, b)
            if (result < 10000 and result not in numbers and result not in newNumbers):
                newNumbers.add(result)

    if (len(newNumbers) > 0):
        numbers.update(newNumbers)
    else:
        break

print(sorted(numbers))

sum = reduce(lambda x, y: x + y, list(numbers))

print(sum)
