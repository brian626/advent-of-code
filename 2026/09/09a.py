
import inspect

lines = []

with open('09.test3', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

mainboard = [list(line) for line in lines]

def printMainboard(mainboard):
    for row in mainboard:
        print(''.join(row))
    print()

def getNeighbors(mainboard, row, col):
    rows = len(mainboard)
    cols = len(mainboard[0])

    up = mainboard[row - 1][col] if row > 0 else None
    left = mainboard[row][col - 1] if col > 0 else None
    down = mainboard[row + 1][col] if row < (rows - 1) else None
    right = mainboard[row][col + 1] if col < (cols - 1) else None

    # print(f'getNeighbors({row},{col}) returning {up}, {left}, {down}, {right}')
    return up, left, down, right

printMainboard(mainboard)

rows = len(mainboard)
cols = len(mainboard[0])

turns = 0

while True:
    turns += 1
    print(f'Turn {turns} starting')
    if turns > 50:
        break

    setTile = False
    for r in range(rows):
        for c in range(cols):
            if mainboard[r][c] != '.':
                # print(f'Skipping ({r},{c})')
                continue
            # else:
                # print(f'Considering ({r},{c})')

            (up, left, down, right) = getNeighbors(mainboard, r, c)

            src = mainboard[r][c]

            # First, rule out edges and obstacles
            canConnectUp = (up is not None and up != '#')
            canConnectLeft = (left is not None and left != '#')
            canConnectDown = (down is not None and down != '#')
            canConnectRight = (right is not None and right != '#')

            # Next, rule out incompatibles
            if canConnectUp:
                if up == 'F': pass
                elif up == '7': pass
                elif up == 'L': canConnectUp = False
                elif up == 'J': canConnectUp = False
                elif up == '|': pass
                elif up == '-': canConnectUp = False

            if canConnectLeft:
                if left == 'F': pass
                elif left == '7': canConnectLeft = False
                elif left == 'L': pass
                elif left == 'J': canConnectLeft = False
                elif left == '|': canConnectLeft = False
                elif left == '-': pass

            if canConnectDown:
                if down == 'F': canConnectDown = False
                elif down == '7': canConnectDown = False
                elif down == 'L': pass
                elif down == 'J': pass
                elif down == '|': pass
                elif down == '-': canConnectDown = False

            if canConnectRight:
                if right == 'F': canConnectRight = False
                elif right == '7': pass
                elif right == 'L': canConnectRight = False
                elif right == 'J': pass
                elif right == '|': canConnectRight = False
                elif right == '-': pass

            # Finally, reduce three possibilities to two
            if canConnectLeft and canConnectRight and canConnectUp:
                if left == 'L' and right == 'J': canConnectUp = False
                elif left == '-' and right == '-': canConnectUp = False

            if canConnectLeft and canConnectRight and canConnectDown:
                if left == 'F' and right == '7': canConnectDown = False
                elif left == 'F' and down == '|': canConnectRight = False

            # if canConnectUp and canConnectDown and canConnectLeft:
            #     if up == '' and down == '':
            #         canConnectLeft = False

            if canConnectUp and canConnectDown and canConnectRight:
                if up == 'F' and down == 'L': canConnectRight = False
                elif down == 'J' and right == 'J': canConnectUp = False
                elif up == '|' and down == 'L': canConnectRight = False
                elif up == 'F' and down == '|': canConnectRight = False

            tile = None

            if canConnectUp and canConnectLeft and not canConnectDown and not canConnectRight:
                tile = 'J'
            elif canConnectUp and not canConnectLeft and canConnectDown and not canConnectRight:
                tile = '|'
            elif canConnectUp and not canConnectLeft and not canConnectDown and canConnectRight:
                tile = 'L'
            elif not canConnectUp and canConnectLeft and canConnectDown and not canConnectRight:
                tile = '7'
            elif not canConnectUp and canConnectLeft and not canConnectDown and canConnectRight:
                tile = '-'
            elif not canConnectUp and not canConnectLeft and canConnectDown and canConnectRight:
                tile = 'F'

            if tile is not None:
                # print(f'  Setting ({r},{c}) to {tile}')
                setTile = True
                mainboard[r][c] = tile
            else:
                print(f'  Not setting ({r},{c}) because {"T" if canConnectUp else "F"} {"T" if canConnectLeft else "F"} {"T" if canConnectDown else "F"} {"T" if canConnectRight else "F"} ')
    print()

    if not setTile:
        break

printMainboard(mainboard)


def scoreMainboard(mainboard) -> int:
    rows = len(mainboard)
    cols = len(mainboard[0])

    time = 0

    for r in range(rows):
        for c in range(cols):
            base = 0
            if mainboard[r][c] == '|': base = 2
            elif mainboard[r][c] == '-': base = 3
            elif mainboard[r][c] == 'F': base = 5
            elif mainboard[r][c] == '7': base = 7
            elif mainboard[r][c] == 'L': base = 11
            elif mainboard[r][c] == 'J': base = 13

            time += base * (1 + r + (c * 1000))

    return time

print(scoreMainboard(mainboard))
