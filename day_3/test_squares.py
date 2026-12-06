from rotated_squares import count_squares


def test_count_squares():

    assert count_squares(['#...#',
                          '.....',
                          '.....',
                          '.....',
                          '#...#']) == 1


    assert count_squares(['#.#.#',
                          '.....',
                          '#.#.#',
                          '.....',
                          '#.#.#']) == 5


    assert count_squares(['#####',
                          '#####',
                          '#####',
                          '#####',
                          '#####']) == 30