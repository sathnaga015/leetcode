from reverse_int import reverse


def test_basic():
    assert reverse(123) == 321
    assert reverse(-123) == -321
    assert reverse(0) == 0
    assert reverse(1200) == 21


def test_overflow_and_bounds():
    assert reverse(1534236469) == 0
    assert reverse(-1534236469) == 0
    assert reverse(1000000003) == 0
    assert reverse(1463847412) == 2147483641
    assert reverse(-1463847412) == -2147483641
