import sys

def main():

    with open(sys.argv[1]) as file:
        program = file.read().strip()
        print(calculate_distance(program))


def calculate_distance(program):
    markers = {'r': 1,
               'o': 2,
               'y': 3,
               'g': 4,
               'b': 5,
               'v': 6}

    previous = 'r'
    total_distance = 0

    for waypoint in program:
        leg = markers[waypoint] - markers[previous]
        if leg <= 0:
            leg += len(markers)

        total_distance += leg
        previous = waypoint

    return total_distance


if __name__ == '__main__':
    main()