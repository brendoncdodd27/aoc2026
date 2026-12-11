#!/bin/python3
import sys
from day4_1 import shortest_cycle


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
    text = ''

    # Your processing goes here
    for line in lines:
        text = text + line
    
    cycle = shortest_cycle(text)
    print(f"{text}\t{cycle}\t{len(cycle)}")


if __name__ == "__main__":
    main()
