from Palindrome import isPalindrome


def test_palindromes():
    assert isPalindrome(0)
    assert isPalindrome(5)
    assert isPalindrome(11)
    assert isPalindrome(121)
    assert isPalindrome(1221)
    assert isPalindrome(12321)
    assert isPalindrome(123454321)


def test_non_palindromes():
    assert not isPalindrome(-121)
    assert not isPalindrome(10)
    assert not isPalindrome(100)
    assert not isPalindrome(123)
    assert not isPalindrome(12310)
