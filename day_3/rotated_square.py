import sys
from itertools import product

def main():

    with open(sys.argv[1]) as file:
        tree_map = file.readlines()

    print(count_squares(tree_map))


def count_squares(tree_map):
    squares = 0
    coords = set()
    grid_size = len(tree_map[0])

    for y, line in enumerate(tree_map):
        for x, c in enumerate(line):
            if c == "#":
                coords.add((x, y))

    for x, y in coords:
         for i in range(1, grid_size):
            if (x + i, y) in coords and (x, y + i) in coords and (x + i, y + i) in coords:
                squares += 1

        for p, q in product(range(1, grid_size), repeat=2):
            if p == 0 and q == 0:
                continue
            elif (x + p, y + q) in coords and (x - q, y + p) in coords and (x - q + p, y + p + q) in coords:
                squares += 1

    return squares


if __name__ == "__main__":
    main()