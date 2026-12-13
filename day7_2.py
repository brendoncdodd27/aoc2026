#!/bin/python3
import sys
import day7_1

def read_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.rstrip("\n") for line in lines]
        lines = [line.rstrip("\r") for line in lines]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def process_instruction(locations, instruction):
    points = {}
    if instruction[0] == 'Midpoint':
        if instruction[1] in locations:
            points[1] = locations[instruction[1]]
            if instruction[2] in locations:
                return True
            if instruction[3] in locations:
                points[3] = locations[instruction[3]]
                vector = ( (points[3][0] - points[1][0]) * 2, (points[3][1] - points[1][1]) * 2 )
                locations[instruction[2]] = ( vector[0] + points[1][0], vector[1] + points[1][1] )
                return True
        if instruction[2] in locations and instruction[3] in locations:
            points[2] = locations[instruction[2]]
            points[3] = locations[instruction[3]]
            vector = ( (points[3][0] - points[2][0]) * 2, (points[3][1] - points[2][1]) * 2 )
            locations[instruction[1]] = ( vector[0] + points[2][0], vector[1] + points[2][1] )
            return True
        return False

    return day7_1.process_instruction(locations, instruction)

def create_inverse_instructions(instructions):
    new_instructions = []
    for instruction in instructions:
        if instruction[2] == 'from':
            offset = instruction[1].split(',')
            for i, component in enumerate(offset):
                offset[i] = component.lstrip('+')
                offset[i] = int(offset[i])
            offset = ( -offset[0], -offset[1])
            new_instructions.append([instruction[3], f"{offset[0]},{offset[1]}", 'from', instruction[0]])

    instructions.extend(new_instructions)

    new_instructions = []
    for instruction in instructions:
        if instruction[1] == 'between':
            new_instructions.append([ 'Midpoint', instruction[2], instruction[4], instruction[0] ])
            new_instructions.append([ 'Midpoint', instruction[4], instruction[2], instruction[0] ])

    instructions.extend(new_instructions)

    return instructions

def find_locations(locations, instructions):
    to_remove = []
    for i, instruction in enumerate(instructions):
        if instruction[1] == 'at':
            if not process_instruction(locations, instruction):
                print(f"Failed to process instruction. - {instruction}")
                continue
            to_remove.append(instruction)
    for instruction in to_remove:
        instructions.remove(instruction)

    to_remove = []
    for instruction in instructions:
        if instruction[2] == 'from':
            if instruction[3] in locations:
                if not process_instruction(locations, instruction):
                    print(f"Failed to process instruction. - {instruction}")
                    continue
                to_remove.append(instruction)
    for instruction in to_remove:
        instructions.remove(instruction)

    to_remove = []
    for instruction in instructions:
        if instruction[1] == 'between':
            if instruction[2] in locations and instruction[4] in locations:
                if not process_instruction(locations, instruction):
                    print(f"Failed to process instruction. - {instruction}")
                    continue
                to_remove.append(instruction)
    for instruction in to_remove:
        instructions.remove(instruction)

    to_remove = []
    for instruction in instructions:
        if instruction[0] == 'Midpoint':
            if instruction[2] in locations and instruction[3] in locations:
                if not process_instruction(locations, instruction):
                    print(f"Failed to process instruction. - {instruction}")
                    continue
                to_remove.append(instruction)
    for instruction in to_remove:
        instructions.remove(instruction)

    return locations, instructions

def evaluate_requirements(instruction):
    if instruction[0] == 'Midpoint':
        return [ instruction[2], instruction[3] ]
    return day7_1.evaluate_requirements(instruction)

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input"
    lines = read_lines(filename)

    instructions = []
    for line in lines:
        instruction = line.split()
        instruction.remove('is')
        instructions.append(instruction)

    instructions = create_inverse_instructions(instructions)

    locations = {}
    prev_locations_len = 0
    while 'X' not in locations:
        locations, instructions = find_locations(locations, instructions)
        if len(locations) > prev_locations_len:
            prev_locations_len = len(locations)
        else:
            print(f"No new locations found this iteration. Remaining instructions:")
            break

    queue = [ 'X' ]
    seen = []
    while queue:
        location = queue.pop(0)
        print(location, end=' ')
        if location in locations:
            print(locations[location], end='')
        for instruction in instructions:
            if instruction[0] == location or (instruction[0] == 'Midpoint' and instruction[1] == location):
                print(f"\t{instruction}", end='')
                new = evaluate_requirements(instruction)
                for item in new:
                    if item not in seen:
                        queue.append(item)
                        seen.append(item)
        print()

    print()
    if locations:
        if 'X' in locations:
            print(f"X - ({locations['X'][0]},{locations['X'][1]})")

if __name__ == "__main__":
    main()
