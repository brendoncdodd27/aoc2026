#!/bin/python3
import sys


def read_lines(filename):
    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f]
        lines = [line.rstrip("\r") for line in f]

    # Drop the last item if it's empty after stripping
    if lines and lines[-1] == "":
        lines.pop()

    return lines

def count_squares(input):
    count = 0

    for top in range(len(input)-1):
        for left in range(len(input[top-1])):
            if input[top][left] != '#':
                continue
            for right in range(left+1, min(len(input[top]), left + len(input) - top)):
                if input[top][right] != '#':
                    continue
                bottom = top + right - left
                if input[bottom][left] == '#' and input[bottom][right] == '#':
                    count = count + 1
    return count

def prompt_for_lines():
        lines = []
        print("Please input map. Add an exclamation point to the last line. Add something other than . or # to quit.:")
        while not lines or lines[-1][-1] != '!':
            lines.append(input())
        lines[-1] = lines[-1][:-1]
        return lines

def main():
    running = True
    filename = sys.argv[1] if len(sys.argv) > 1 else "prompt"
    if filename != "prompt":
        lines = read_lines(filename)

    while True:
        if filename == 'prompt':
            lines = prompt_for_lines()

        for line in lines:
            for char in line:
                if char != '.' and char != '#' and char != '!':
                    running = False

        if not running:
            break

        print(f"Squares: {count_squares(lines)}")

        if filename != "prompt":
            running = False

if __name__ == "__main__":
    main()
