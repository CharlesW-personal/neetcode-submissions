class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        h = set()
        l, r = 0, 0
        maxlen = 0

        while r < len(s):
            length = r - l + 1
            if s[r] not in h:
                h.add(s[r])
                r += 1
                maxlen = max(maxlen, length)

            else:
                h.discard(s[l])
                l += 1
        
        return maxlen
