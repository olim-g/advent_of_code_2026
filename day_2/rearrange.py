import sys


def main():

    with open(sys.argv[1]) as file:
            program = file.read().strip()
            print(rearrange(program))


def rearrange(program):
    new_program = ''

    count = {'r': 0,
             'v': 0,
             'b': 0,
             'g': 0,
             'y': 0,
             'o': 0,
    }

    for waypoint in program:
        count[waypoint] += 1

    for i in count:
        new_program += i * count[i]

    return new_program

if __name__ == "__main__":
     main()