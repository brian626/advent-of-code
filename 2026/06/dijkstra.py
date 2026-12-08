import heapq


def dijkstra(graph, start):
  # Track the shortest known distance to each node, starting at infinity
  distances = {node: float('inf') for node in graph}
  distances[start] = 0

  # Priority queue stores tuples of (current_distance, node)
  priority_queue = [(0, start)]

  while priority_queue:
    current_distance, current_node = heapq.heappop(priority_queue)

    # Skip processing if we already found a shorter path to this node
    if current_distance > distances[current_node]:
      continue

    # Check all neighbors of the current node
    for neighbor, weight in graph[current_node].items():
      distance = current_distance + weight

      # If a shorter path to the neighbor is found, update and push to queue
      if distance < distances[neighbor]:
        distances[neighbor] = distance
        heapq.heappush(priority_queue, (distance, neighbor))

  predecessors = {node: None for node in graph}

  for node, distance in distances.items():
    for neighbor, weight in graph[node].items():
        if distances[neighbor] == distance + weight:
            predecessors[neighbor] = node

  return distances, predecessors


# # Example usage:
# sample_graph = {
#     'A': {'B': 4, 'C': 2},
#     'B': {'A': 4, 'C': 5, 'D': 10},
#     'C': {'A': 2, 'B': 5, 'D': 3},
#     'D': {'B': 10, 'C': 3},
# }

# shortest_distances = dijkstra(sample_graph, 'A')
# print(shortest_distances)
# # Output: {'A': 0, 'B': 4, 'C': 2, 'D': 5}
