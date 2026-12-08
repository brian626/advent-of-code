
lines = []

with open('03.test', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

grid = lines
rows = len(grid)
cols = len(grid[0])

trees = []

for r in range(cols):
    for c in range(rows):
        if (grid[r][c] == '#'):
            print(f'({r}, {c}) is a tree')
            trees.append((r, c))

squares = 0
# squares = set()

for t in trees:
    ul_tree = (t[0], t[1])
    # print(f'upper left tree: {ul_tree}')

    for r in range(t[0] + 1, rows):
        for c in range(t[1] + 1, cols):
            width = r - t[0]
            height = c - t[1]
            if (width != height):
                 continue

            # print(f'upper left tree: {ul_tree}, looking at rows {t[0] + 1} and up, columns {t[1] + 1} and up')
            ur_tree = (t[0], c)
            ll_tree = (r, t[1])
            lr_tree = (r, c)

            if (ur_tree in trees and
                ll_tree in trees and
                lr_tree in trees):
                    print(f'square at ({ul_tree}), ({ur_tree}), ({ll_tree}), ({lr_tree})')
                    squares += 1
                    # squares.add(((r, c), (t[0], c), (r, t[1]), (r, c)))

print(squares)
# print(len(squares))


# Idea: For each tree, see if there are three other trees such that:
#       Two other tree are N steps away
#       One other tree is N*2 steps away
#
#       Ignore trees "above" the starting tree so we don't look backward
#
#       Do we have to check candidates to make sure they're actually squares?

# Idea: For each tree, do the same search as in the non-rotated case as well
#       as each rotated step
#
#       How do we define "rotation" in the general case?
#       UL: X+1
#       UR: Y+1
#       LL: Y-1
#       LR: X-1
