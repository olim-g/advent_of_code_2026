from rearrange import rearrange

def test_rearrange():
    assert rearrange('rybryb') == 'rrbbyy'
    assert rearrange('vrvbvg') == 'rvvvbg'