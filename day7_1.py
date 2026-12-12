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

def find_location(instructions, requirements, target='SHOVEL'):
    order_of_operations = []
    stack = [ target ]
    while (stack):
        current = stack.pop()
        if current in order_of_operations:
            order_of_operations.remove(current)
        order_of_operations.append(current)
        for requirement in requirements[current]:
            stack.append(requirement)

    while order_of_operations:
        operation = order_of_operations.pop()
        print(f"{operation}, ", end='')
    print()

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input7"
    lines = read_lines(filename)

    instructions = {}
    requirements = {}
    for line in lines:
        instruction = line.split()
        instruction.remove('is')
        instructions[instruction[0]] = instruction
        requirements[instruction[0]] = evaluate_requirements(instruction)

    find_location(instructions, requirements)

if __name__ == "__main__":
    main()
