from twosum import twoSum, threeSum, fourSum


def _normalize(list_of_lists):
    return sorted([tuple(sorted(sub)) for sub in list_of_lists])


def test_two_sum():
    assert twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert twoSum([3, 2, 4], 6) == [1, 2]
    assert twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]


def test_three_sum():
    assert _normalize(threeSum([-1, 0, 1, 2, -1, -4])) == _normalize([[-1, -1, 2], [-1, 0, 1]])


def test_four_sum():
    assert _normalize(fourSum([1, 0, -1, 0, -2, 2], 0)) == _normalize(
        [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    )
    assert fourSum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    assert fourSum([], 0) == []
    assert fourSum([1, 2, 3], 6) == []
