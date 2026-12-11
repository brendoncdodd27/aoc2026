#!/bin/python3
import sys

def shortest_cycle_wild(text: str) -> str:
    for period in range(1, len(text) + 1):
        block = ['?'] * period
        is_valid_period = True
        for position, char in enumerate(text):
            if char == '?':
                continue
            slot = position % period
            if block[slot] == '?':
                block[slot] = char
            elif block[slot] != char:
                is_valid_period = False
                break
        if is_valid_period:
            return ''.join(block)

    return ""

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
    count = 0

    longest_line = 0
    for line in lines:
        if len(line) > longest_line:
            longest_line = len(line)

    # Your processing goes here
    for line in lines:
        cycle = shortest_cycle_wild(line)
        count += len(cycle)
        print(f"{line:<{longest_line}}\t{cycle}\t{len(cycle)}")
    print(f"Total: {count}")

if __name__ == "__main__":
    main()
