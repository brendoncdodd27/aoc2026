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

def rotate_right(x, y):
    return -y, x

def count_squares(input):
    count = 0
    tr_delta = (0, 0)

    for Ay in range(len(input) - 1):
        for Ax in range(len(input[Ay]) - 1):
            if input[Ay][Ax] != '#':
                continue
            for By in range(Ay, len(input) - 1):
                for Bx in range(Ax + 1, len(input[By])):
                    if input[By][Bx] != '#':
                        continue
                    ABdelta = (Bx - Ax, By - Ay)
                    Cx, Cy = tuple(a + b for a, b in zip(rotate_right(*ABdelta),(Ax, Ay)))
                    if Cx < 0 or Cy >= len(input) or input[Cy][Cx] != '#':
                        continue
                    Dx, Dy = tuple(a + b for a, b in zip((Cx, Cy),ABdelta))
                    if Dx >= 0 and Dy < len(input) and input[Dy][Dx] == '#':
                        count += 1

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
