
lines = []

with open('02.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

print(lines[0])

program = list(lines[0])

current_waypoint = 'r'

distances = {
    'ro': 1, 'ry': 2, 'rg': 3, 'rb': 4, 'rv': 5, 'rr': 6,
    'oy': 1, 'og': 2, 'ob': 3, 'ov': 4, 'or': 5, 'oo': 6,
    'yg': 1, 'yb': 2, 'yv': 3, 'yr' :4, 'yo': 5, 'yy': 6,
    'gb': 1, 'gv': 2, 'gr': 3, 'go' :4, 'gy': 5, 'gg': 6,
    'bv': 1, 'br': 2, 'bo': 3, 'by' :4, 'bg': 5, 'bb': 6,
    'vr': 1, 'vo': 2, 'vy': 3, 'vg' :4, 'vb': 5, 'vv': 6,
}
total_distance = 0

while(program and len(program) > 0):
    print(program, len(program), total_distance)
    max_distance = 0
    max_instruction = ''
    for p in program:
        d = distances[f'{current_waypoint}{p}']
        if (d > max_distance):
            max_distance = d
            max_instruction = p

    print(f'instruction is {max_instruction}')
    total_distance += distances[f'{current_waypoint}{max_instruction}']
    current_waypoint = max_instruction

    print(f'program was {program}')
    program.remove(max_instruction)
    print(f'program is now {program}')

print(total_distance)
