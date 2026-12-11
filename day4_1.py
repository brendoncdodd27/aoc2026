#!/bin/python3
import sys
import math


def read_lines(filename):
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.rstrip("\n") for line in lines]
        lines = [line.rstrip("\r") for line in lines]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def shortest_cycle(text):
    print(text)
    for period in range(1, len(text)+1):
        block = ['?'] * period
        for i, char in enumerate(text):
            if char == '?':
                continue
            if block[i % period] == '?':
                block[i % period] = char
            if block[i % period] != char:
                break
        else:
            print(''.join(block))
            return ''.join(block)
    print(f"{''.join(block)} FAIL")

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "input"
    lines = read_lines(filename)
    total = 0

    for line in lines:
        cycle = shortest_cycle(line)
        print()
        total += len(cycle)

    print(f"Total: {total}")

if __name__ == "__main__":
    main()
