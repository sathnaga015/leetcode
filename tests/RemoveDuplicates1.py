"""Utilities for removing duplicates from sorted lists.

This module implements a simple, in-place algorithm to remove duplicates
from a sorted list of integers and return the number of unique elements.
"""

from typing import List


def removeDuplicates(nums: List[int]) -> int:
    """Remove duplicates from a sorted list in-place.

    Args:
        nums: A list of integers sorted in non-decreasing order. The function
            modifies the list in-place such that the first `k` elements are the
            unique elements.

    Returns:
        The number `k` of unique elements. After the function returns `nums[:k]`
        contains the unique elements.

    Complexity:
        Time: O(n)
        Space: O(1) additional space
    """

    if not nums:
        return 0

    # write points to the index where the next unique element should be placed
    write = 1

    for read in range(1, len(nums)):
        if nums[read] != nums[read - 1]:
            nums[write] = nums[read]
            write += 1

    return write
