#!/bin/python3
import sys
from math import sqrt
import day6_1

def shortest_path(graph, start, early_exit=None):
    visited = {}

    queue = [(start, 0)]
    while queue:
        node, distance = queue.pop(0)
        if node in visited:
            if distance < visited[node]:
                visited[node] = distance
            continue
        visited[node] = distance
        if node == early_exit:
            break
        for adjacency in graph[node]:
            queue.append((adjacency, distance+graph[node][adjacency]))

    return visited

def calculate_diamond(center, distance):
    diamond = []

    diamond.append((center[0]-distance, center[1]))
    for offset in range(-distance + 1, distance):
        diamond.append((center[0] + offset, center[1] + distance - abs(offset)))
        diamond.append((center[0] + offset, center[1] - distance + abs(offset)))
    diamond.append((center[0] + distance, center[1]))

    return diamond

def read_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.rstrip("\n") for line in lines]
        lines = [line.rstrip("\r") for line in lines]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def main():
    distance_tables = {}
    known_points = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    target = '2026'

    filename = sys.argv[1] if len(sys.argv) > 1 else "input6"
    lines = read_lines(filename)

    graph = day6_1.build_graph(lines)
    
    corners = []
    for node in graph:
        if len(graph[node]) == 2:
            corners.append(node)

    for node in known_points:
        distance_tables[node] = shortest_path(graph, node)

    corner_diamonds = {}
    for corner in corners:
        corner_diamonds[corner] = []
        for node in known_points:
            corner_diamonds[corner].append(calculate_diamond(known_points[node], distance_tables[node][corner]))
        for point in corner_diamonds[corner][0]:
            if point in corner_diamonds[corner][1] and point in corner_diamonds[corner][2]:
                known_points[corner] = point
                distance_tables[corner] = shortest_path(graph, corner)
                break

    target_diamonds = []
    for node in known_points:
        target_diamonds.append(calculate_diamond(known_points[node], distance_tables[node][target]))

    answer = set.intersection(*map(set, target_diamonds))
    print(f"Answer: {answer}")

if __name__ == "__main__":
    main()
