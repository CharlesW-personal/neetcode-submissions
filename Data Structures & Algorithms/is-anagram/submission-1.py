class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        shashm = {}
        thashm = {}

        for i in range(len(s)):
            shashm[s[i]] = 1 + shashm.get(s[i], 0)
            thashm[t[i]] = 1 + thashm.get(t[i], 0)

        return shashm == thashm 