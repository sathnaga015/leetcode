from Anagram import isAnagram


def test_basic_cases():
    assert isAnagram("anagram", "nagaram")
    assert isAnagram("listen", "silent")


def test_edge_cases():
    assert not isAnagram("a", "")
    assert not isAnagram("a", "A")
    assert isAnagram("", "")
    assert isAnagram("a gentleman", "elegant man")
    assert isAnagram("ééà", "àéé")


def test_scale():
    n = 10000
    s = "a" * n + "b" * n
    t = "b" * n + "a" * n
    assert isAnagram(s, t)
