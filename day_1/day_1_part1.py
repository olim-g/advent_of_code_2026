import statistics
import sys
from collections import Counter

def main():
    with open(sys.argv[1]) as file:
        input_numbers = [int(n) for n in file]
        values = commonest(input_numbers)

    product = values[0] * values[1] * values[2]

    print(product)


def commonest(numbers):
    values = []

    while len(values) < 3:
        mode = statistics.mode(numbers)
        if mode not in values:
            values.append(mode)
        else:
            numbers.remove(mode)

    return values


if __name__ == "__main__":
    main()