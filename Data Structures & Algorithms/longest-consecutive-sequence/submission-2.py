class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hashset = set(nums)
        longest = 0
        
        for i in hashset:
            if (i-1) not in hashset:
                counter = 1
                while i + counter in hashset:
                    counter += 1
                longest = max(longest,counter)
        
        return longest



        