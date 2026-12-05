class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = ""
        s = s.lower()
        for c in s:
            if c.isalnum():
                s2 += c
        if len(s2) <= 1:
            return True
        for i in range(0, len(s2)):
            j = len(s2) - 1 - i
            if i == j or i > j:
                return True
            c = s2[i]
            d = s2[j]
            if c != d:
                return False