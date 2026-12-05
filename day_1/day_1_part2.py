import sys
from collections import Counter
import math

def main():
    with open(sys.argv[1]) as file:
        input_numbers = [int(n) for n in file]
        values = least_common(input_numbers)

    print(math.prod(values))


def least_common(numbers):
    values = []
    counted = Counter(numbers).most_common()

    while len(values) < 3:
        values.append(counted.pop()[0])

    return values


if __name__ == "__main__":
    main()