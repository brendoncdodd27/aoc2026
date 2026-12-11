#!/bin/python3
import sys

waypoint_values = { 'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6 }

def read_lines(filename):
    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f]
        lines = [line.rstrip("\r") for line in lines]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def calculate_total_distance(program):
    pos = 1
    total_distance = 0
    for waypoint in program:
        dest = waypoint_values[waypoint]
        if (dest > pos):
            delta = dest - pos
        else:
            delta = len(waypoint_values) + dest - pos
        pos = dest
        total_distance = total_distance + delta
    return total_distance

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input2"
    programs = read_lines(filename)

    for program in programs:
        new_program = ""
        remaining_waypoints = { 'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0 }
        for waypoint in program:
            remaining_waypoints[waypoint] = remaining_waypoints[waypoint] + 1
        new_program = 'r' * remaining_waypoints['r'] + 'v' * remaining_waypoints['v'] + 'b' * remaining_waypoints['b'] + 'g' * remaining_waypoints['g'] + 'y' * remaining_waypoints['y'] + 'o' * remaining_waypoints['o']
        print(f"{program}\n{new_program}\nDistance: {calculate_total_distance(new_program)}\tOld Distance: {calculate_total_distance(program)}")

if __name__ == "__main__":
    main()
