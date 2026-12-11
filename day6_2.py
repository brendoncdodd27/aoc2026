#!/bin/python3
import sys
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
            queue.append((adjacency, distance+1))

    return visited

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
    filename = sys.argv[1] if len(sys.argv) > 1 else "input6"
    lines = read_lines(filename)

    known_points = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    target = '2026'

    graph = day6_1.build_graph(lines)

    for node in known_points:
        print(f"{node}: {known_points[node]}\tDistance: {shortest_path(graph, node, target)[target]}")

if __name__ == "__main__":
    main()
