class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        word = {}
        for c in s:
            if c not in word:
                word[c] = 1
            else:
                word[c] = word[c] + 1
        for c in t:
            if c not in word:
                return False
            elif word[c] == 0:
                return False
            else:
                word[c] = word[c] - 1
        return True