from dijkstra import dijkstra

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
        return f'{self.id}, {self.others})'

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

adjacencyGraph = {}
for node in grid:
    neighbors = {}
    for n in node.others:
        neighbors[n] = 1
    adjacencyGraph[node.id] = neighbors

# print(adjacencyGraph)

def shortestPath(predecessors, target) -> list:
        path = []
        current_node = target

        # Backtrack from the target node using predecessors
        while current_node:
            path.append(current_node)
            current_node = predecessors[current_node]

        # Reverse the path and return it
        path.reverse()

        return path


for cn in cornerNodes:
    shortestDistances, predecessors = dijkstra(adjacencyGraph, cn.id)

    if ((shortestDistances['2'] - shortestDistances['1'] == 11) and
        (shortestDistances['3'] - shortestDistances['2'] == 3)):
        print(f'success with corner node {cn}')
        print(shortestDistances['1'])
        print(shortestDistances['2'])
        print(shortestDistances['3'])
        # print(predecessors)
        # print(shortest_distances['2026'])

        # light1 = [n for n in grid if id == '1'][0]
        # light1.x = 47
        # light1.y = 30

        # light2 = [n for n in grid if id == '2'][0]
        # light2.x = 29
        # light2.y = 59

        # light3 = [n for n in grid if id == '3'][0]
        # light3.x = 56
        # light3.y = 35

        # path = shortestPath(predecessors, '1')
        # print(path)
        # path = shortestPath(predecessors, '2')
        # print(path)
        # path = shortestPath(predecessors, '3')
        # print(path)
        # path = shortestPath(predecessors, '2026')
        # print(path)

        break
