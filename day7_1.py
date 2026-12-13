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

def evaluate_requirements(instruction):
    if instruction[1] == 'at':
        return []
    if instruction[1] == 'between':
        return [ instruction[2], instruction[4] ]
    if instruction[2] == 'from':
        return [ instruction[3] ]
    raise ValueError(f"Invalid instruction. {instruction[0]} is {' '.joins(instruction[1:])} - Actual value - {instruction}")

def process_instruction(locations, instruction):
    if instruction[1] == 'at':
        coordinates = instruction[2].split(',')
        for i, component in enumerate(coordinates):
            if component[0] == '+':
                coordinates[i] = int(component[1:])
            else:
                coordinates[i] = int(component)
        locations[instruction[0]] = tuple(coordinates)
        return True
    
    if instruction[1] == 'between':
        if not (instruction[2] in locations and instruction[4] in locations):
            return False
        point1 = locations[instruction[2]]
        point2 = locations[instruction[4]]
        location = ( (point1[0] + point2[0]) // 2, (point1[1] + point2[1]) //2 )
        locations[instruction[0]] = location
        return True

    if instruction[2] == 'from':
        if instruction[3] not in locations:
            return False
        offset = instruction[1].split(',')
        for i, component in enumerate(offset):
            if component[0] == '+':
                offset[i] = int(component[1:])
                continue
            offset[i] = int(component)
        location = ( locations[instruction[3]][0] + offset[0], locations[instruction[3]][1] + offset[1] )
        locations[instruction[0]] = location
        return True

    raise ValueError(f"Invalid instruction. {instruction[0]} is {' '.joins(instruction[1:])} - Actual value - {instruction}")

def find_location(instructions, requirements, target='SHOVEL', process_instruction=process_instruction):
    order_of_operations = [ target ]
    stack = [ target ]
    while (stack):
        current = stack.pop()
        if current in order_of_operations:
            order_of_operations.remove(current)
            print()
        order_of_operations.append(current)
        for requirement in requirements[current]:
            stack.append(requirement)

    locations = {}
    for operation in order_of_operations[::-1]:
        if not process_instruction(locations, instructions[operation]):
            print(f"Failed to find {operation}.")

    return locations

def generate_instructions_and_requirements(lines):
    instructions = {}
    requirements = {}
    for line in lines:
        instruction = line.split()
        instruction.remove('is')
        instructions[instruction[0]] = instruction
        if instruction[0] not in requirements:
            requirements[instruction[0]] = evaluate_requirements(instruction)
    return (instructions, requirements)

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input7"
    lines = read_lines(filename)

    locations = find_location(*generate_instructions_and_requirements(lines))

    for location in locations:
        print(f"{location} {locations[location]}")

if __name__ == "__main__":
    main()
