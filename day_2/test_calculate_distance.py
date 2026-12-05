from calculate_distance import calculate_distance

def test_calculate_distance():
    assert calculate_distance('roygbv') == 11
    assert calculate_distance('vbgyor') == 30
    assert calculate_distance('vvvvvv') == 35
