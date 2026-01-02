from typing import List


def twoSum(nums: List[int], target: int) -> List[int]:
    num_to_index = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], i]
        num_to_index[num] = i

def threeSum(nums: List[int]) -> List[List[int]]:
    nums.sort()
    result = []
    #stop at len(nums) -2 because we need at least 3 numbers to continue
    for i in range(len(nums) - 2):
        # Skip duplicate values for the first number
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        #initialize two pointers to find pairs that together with nums[i] sum to zero
        left, right = i + 1, len(nums) - 1
        # Use two-pointer technique to find pairs
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                #sum is too small, move left pointer forward to increase sum (since array is sorted)
                left += 1
            elif total > 0:
                #sum is too large, move right pointer backwards to decrease sum
                right -= 1
            else:
                # Found a triplet that sums to zero
                result.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    #move left pointer forward to skip identical elements
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    #move right pointer backwards to skip identical elements
                    right -= 1
                # Move both pointers after finding a valid triplet to look for new pairs
                left += 1
                right -= 1
    return result

def fourSum(nums: List[int], target: int) -> List[List[int]]:
    #first sort the list
    nums.sort()
    results = []

    n = len(nums)

    if n < 4:
        return results
    
    # stop at len(nums) - 3 because we need 4 numbers to continue

    for i in range(n-3):
        if i > 0 and nums[i] == nums[i-1] :
            #skip the identical elements for first
            continue
        #prune smallest possible sum with current i
        if nums[i] + nums[i+1] + nums[i+2] + nums[i+3] > target:
            break
        #prune largest possible sum with current i
        if nums[i] + nums[n-1] + nums[n-2] + nums[n-3] < target:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                # skip identical elements for second
                continue
            #prune smallest possible sum with current i and j
            if nums[i] + nums[j] + nums[j+1] + nums[j+2] > target:
                break
            #prune largest possible sum with current i and j
            if nums[i] + nums[j] + nums[n-1] + nums[n-2] < target:
                continue

            left,right = j + 1, n-1

            while left < right :

                total = nums[i] + nums[j] + nums[left] + nums[right]

                if total < target:
                    left += 1 #move left pointer to increase the sum
                elif total > target:
                    right -= 1 #move right pointer to decrease the sum
                else:
                    #got the match
                    results.append([nums[i], nums[j], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left+1]:
                        left += 1 #skip identical elements for left
                    while left < right and nums[right] == nums[right-1]:
                        right -=1 #skip identical elements for right
                    #move the left and right pointer to identify the next pair if any
                    left +=1
                    right -=1
    return results

if __name__ == "__main__":
    def _normalize(list_of_lists):
        return sorted([tuple(sorted(sub)) for sub in list_of_lists])

    # twoSum tests
    assert twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert twoSum([3, 2, 4], 6) == [1, 2]
    assert twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]

    # threeSum tests
    assert _normalize(threeSum([-1, 0, 1, 2, -1, -4])) == _normalize([[-1, -1, 2], [-1, 0, 1]])

    # fourSum tests
    assert _normalize(fourSum([1, 0, -1, 0, -2, 2], 0)) == _normalize([[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert fourSum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    assert fourSum([], 0) == []
    assert fourSum([1, 2, 3], 6) == []

    print("All tests passed")