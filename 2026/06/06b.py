
lines = []

with open('06.input', 'r') as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

class Node:
    def __init__(self, line):
        (id, otherList) = line.split('-')
        self.id = id
        self.others = otherList.split(',')

    def __str__(self):
        return f'{self.id}, {self.others}'

grid: list[Node] = []

def distanceToEdge(node: Node, edges: list[int]) -> int:
    distance = 0
    neighbors = [o for o in node.others]
    newNeighbors = []

    while True:
        distance += 1
        for nb in neighbors:
            nbNode = [n for n in grid if n.id == nb][0]
            if nbNode.id in edges:
                return distance
            else:
                for n in nbNode.others:
                    newNeighbors.append(n)


for line in lines:
    newNode = Node(line)
    grid.append(newNode)

# for node in grid:
#     print(node)

for node in grid:
    for other in node.others:
        # print(f'looking up node {other}')
        otherNodes = [n for n in grid if n.id == other]
        if not otherNodes:
            newNode = Node(f'{other}-{node.id}')
            grid.append(newNode)
            otherNode = newNode
        else:
            otherNode = otherNodes[0]

        if node.id not in otherNode.others:
            otherNode.others.append(node.id)

cornerNodes = [n for n in grid if len(n.others) == 2]
edgeNodes = [n for n in grid if len(n.others) == 3]
interiorNodes = [n for n in grid if len(n.others) == 4]

while len(interiorNodes) > 1:
    print(len(grid), len(cornerNodes), len(edgeNodes), len(interiorNodes), flush=True)

    # for cn in cornerNodes:
    #     for i in interiorNodes:
    #         i.others = [n for n in i.others if i.id != cn.id]

    edgeValues = [e.id for e in edgeNodes]

    for i in interiorNodes:
        print(f'trimming edges from {i}')
        i.others = [n for n in i.others if n not in edgeValues]
        print(f'trimmed edges, now {i}')

    grid = interiorNodes

    cornerNodes = [n for n in grid if len(n.others) == 2]
    edgeNodes = [n for n in grid if len(n.others) == 3]
    interiorNodes = [n for n in grid if len(n.others) == 4]

print(interiorNodes[0])
