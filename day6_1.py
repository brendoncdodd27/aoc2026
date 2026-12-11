#!/bin/python3
import sys


def read_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.rstrip("\n") for line in lines]
        lines = [line.rstrip("\r") for line in lines]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def build_graph(lines):
    graph = {}

    for line in lines:
        node, adjacencies = line.split('-')
        adjacencies = adjacencies.split(',')

        if node not in graph.keys():
            graph[node] = {}
        for adjacency in adjacencies:
            if adjacency not in graph.keys():
                graph[adjacency] = {}
            graph[adjacency][node] = 1
            graph[node][adjacency] = 1

    return graph

def calculate_eccentricity(graph, start):
    eccentricity = 0
    stack = [(start, 0)]
    seen = {}

    while stack:
        node, distance = stack.pop()
        if node in seen:
            if distance >= seen[node]:
                continue
        seen[node] = distance

        for adjacency in graph[node]:
            stack.append((adjacency, distance+1))

    for node in seen:
        if seen[node] > eccentricity:
            eccentricity = seen[node]
   
    return eccentricity

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input"
    lines = read_lines(filename)

    graph = build_graph(lines)
    min_eccentricity = len(graph)
    center_nodes = []

    for node in graph:
        eccentricity = calculate_eccentricity(graph, node)
        print(f"{node} {eccentricity}")
        if eccentricity == min_eccentricity:
            center_nodes.append(node)
        if eccentricity < min_eccentricity:
            center_nodes = [node]
            min_eccentricity = eccentricity

    print(f"Center Node(s): {center_nodes}\tEccentricity: {min_eccentricity}")

if __name__ == "__main__":
    main()
