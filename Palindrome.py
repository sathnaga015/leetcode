def isPalindrome(self, x: int) -> bool:
    # Negative numbers are not palindromes. Numbers ending with 0 are not palindromes unless the number is 0.
    if x < 0 or (x % 10 == 0 and x != 0):
        return False

    reverted = 0
    # Build the reversed number for the last half of digits
    while x > reverted:
        reverted = reverted * 10 + x % 10
        x //= 10

    # For even digit counts, x == reverted. For odd counts, discard the middle digit: x == reverted // 10
    return x == reverted or x == reverted // 10