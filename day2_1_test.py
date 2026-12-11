#!/bin/python3

waypoints = {
        'r': 1,
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6
}

programs = []

with open('testinput2-1', 'r') as file:
    programs = file.readlines()

programs[:] = [program.rstrip() for program in programs]

if programs[-1] == "":
    del programs[-1]

for program in programs:
    pos = 1
    total_distance = 0
    distance_display = ""
    for waypoint in program:
        dest = waypoints[waypoint]
        if (dest > pos):
            delta = dest - pos
        else:
            delta = len(waypoints) + dest - pos
        pos = dest
        total_distance = total_distance + delta
        distance_display = distance_display + str(delta)
    print(f"{program}\n{distance_display}\nDistance: {total_distance}\n")

