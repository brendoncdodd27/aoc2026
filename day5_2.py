#!/bin/python3
import sys
import day5_1

possible_values = set()

def process_instruction(display, instruction):
    prev_display = display
    display = day5_1.process_instruction(display, instruction)
    if len(display) > 4:
        return prev_display
    return display

def process_instructions(instructions):
    stack = ['0']
    seen = set()

    while stack:
        display = stack.pop()
        if display in seen:
            continue
        seen.add(display)
        yield int(display)

        for instruction in instructions:
            candidate = process_instruction(display, instruction)
            if (candidate not in seen):
                stack.append(candidate)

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
    filename = sys.argv[1] if len(sys.argv) > 1 else "input"
    
    lines = read_lines(filename)

    print("Processing instructions:")
    for line in lines:
        for value in process_instructions(line.split()):
            possible_values.add(value)
    
    total = 0
    for value in possible_values:
        total += value

    print(f"Possible values: {possible_values}")
    print(f"Total: {total}")

if __name__ == "__main__":
    main()
