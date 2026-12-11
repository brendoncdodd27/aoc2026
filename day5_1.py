#!/bin/python3
import sys
import math

def process_instruction(display: str, instruction: str) -> str:
    if instruction == "[oct]":
        return f"{int(display):o}"
    if instruction == "[bksp]":
        if display[:-1] == '':
            return '0'
        return display[:-1]
    if instruction[0] == '[' and instruction[2] == ']':
        if display == '0':
            return instruction[1]
        return display + instruction[1]
    if instruction[1] == '*':
        return str(int(display) * int(instruction[2]))
    if instruction[1] == '/':
        return str(math.floor(int(display) / int(instruction[2])))
    if instruction[2] == '-' and instruction[3] == '>':
        display = list(display)
        for i, char in enumerate(display):
            if char == instruction[1]:
                display[i] = instruction[4]
        return ''.join(display)

def can_be_first(instruction):
    if instruction[0] == '[' and instruction[2] == ']':
        return True
    if instruction[2] == '-' and instruction[3] == '>':
        return True
    return False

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
    possible_values = set()

    # Your processing goes here
    for line in lines:
        instructions = line.split()
        for instruction in instructions:
            print(f"{instruction} ", end='')
        print()
        total = 0
        for instruction1 in instructions:
            if not can_be_first(instruction1):
                continue
            display1 = process_instruction('0', instruction1)
            if display1 not in possible_values:
                print(f"{instruction1:<24}\t{display1}")
                total += int(display1)
                possible_values.add(display1)
            for instruction2 in instructions:
                display2 = process_instruction(display1, instruction2)
                if display2 not in possible_values:
                    print(f"{instruction1:<6} {instruction2:<17}\t{display2}")
                    total += int(display2)
                    possible_values.add(display2)
                for instruction3 in instructions:
                    display3 = process_instruction(display2, instruction3)
                    if display3 not in possible_values:
                        print(f"{instruction1:<6} {instruction2:<6} {display2:<3} {instruction3:<6}\t{display3}")
                        total += int(display3)
                        possible_values.add(display3)

        print(f"Total: {total}")

if __name__ == "__main__":
    main()
