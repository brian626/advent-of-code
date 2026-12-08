
lines = []

with open('07.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

locations = {}
unknowns = {}

for line in lines:
    parts = line.split(' ')
    location = parts[0]
    if "is at" in line:
        x, y = [int(coord) for coord in parts[3].split(',')]
        locations[location] = (x, y)
    else:
        unknowns[location] = ' '.join(parts)

# print(locations)
# print(unknowns)

locationQueue = [unknowns['SHOVEL']]

turns = 0
while 'SHOVEL' not in locations:
    turns += 1
    # if turns > 10:
    #     break

    instruction = locationQueue.pop(0)
    parts = instruction.split(' ')

    print()
    print(f'Turn #{turns}: popped instruction {instruction}')

    # Case 1: From
    if "from" in instruction:
        print('  Case 1: From')
        startingLocation = parts[4]
        if startingLocation in locations:
            print(f'  Starting location known: {locations[startingLocation]}')
            xDelta, yDelta = [int(delta) for delta in parts[2].split(',')]
            locations[parts[0]] = (locations[startingLocation][0] + xDelta,
                                   locations[startingLocation][1] + yDelta)
            del unknowns[parts[0]]
            print(f'  Set {parts[0]} to {locations[parts[0]]}')
        else:
            print('  Starting location unknown')
            locationQueue.insert(0, instruction)
            locationQueue.insert(0, unknowns[startingLocation])

    # Case 2: Between
    elif "between" in instruction:
        location1 = parts[3]
        location2 = parts[5]
        print(f'  Case 2: Between {location1} and {location2}')
        if location1 in locations and location2 in locations:
            print('  Both locations known')
            loc1 = locations[location1]
            loc2 = locations[location2]
            locX = int((loc1[0] + loc2[0]) / 2)
            locY = int((loc1[1] + loc2[1]) / 2)
            locations[parts[0]] = (locX, locY)
            del unknowns[parts[0]]
            print(f'  Set {parts[0]} to {locations[parts[0]]}')
        elif location1 in locations:
            print(f'  Location {location1} known, location {location2} unknown')
            locationQueue.insert(0, instruction)
            locationQueue.insert(0, unknowns[location2])
        elif location2 in locations:
            print(f'  Location {location2} known, location {location1} unknown')
            locationQueue.insert(0, instruction)
            locationQueue.insert(0, unknowns[location1])
        else:
            print('  Neither location known')
            locationQueue.insert(0, instruction)
            locationQueue.insert(0, unknowns[location1])
            locationQueue.insert(0, unknowns[location2])

# print()
# print(locations)
# print(unknowns)

print(locations['SHOVEL'])
