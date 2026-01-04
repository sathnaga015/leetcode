from Container_Most_Water import maxArea


def brute_force_max_area(height):
    n = len(height)
    best = 0
    for i in range(n):
        for j in range(i + 1, n):
            best = max(best, min(height[i], height[j]) * (j - i))
    return best


def test_example_case():
    assert maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_empty_and_small():
    assert maxArea([]) == 0
    assert maxArea([1]) == 0
    assert maxArea([1, 1]) == 1


def test_monotonic():
    assert maxArea([1, 2, 3, 4, 5]) == 6
    assert maxArea([5, 4, 3, 2, 1]) == 6


def test_equal_heights_and_zeros():
    assert maxArea([5, 5, 5, 5]) == 15
    assert maxArea([0, 0, 0]) == 0


def test_bruteforce_verification_on_medium():
    # medium symmetric mountain to validate correctness against brute force
    n = 200
    heights = list(range(1, n + 1)) + list(range(n, 0, -1))  # length 399
    assert maxArea(heights) == brute_force_max_area(heights)
