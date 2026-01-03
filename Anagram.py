def isAnagram(s: str, t: str) -> bool:
    # it is not anagram, if the length is not same
    if len(s) != len(t):
        return False


    freq_map = {}
    # get the frequency map of each character in s
    for char in s:
        freq_map[char] = freq_map.get(char,0) + 1

    # decrement the map from the next string
    for char in t:
        if char not in freq_map or freq_map[char] == 0:
            return False
    
        freq_map[char] -= 1
 
    return True


