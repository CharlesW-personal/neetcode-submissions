class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        groups = [[] for i in range(len(nums) + 1)]

        counts = {}

        for i in nums:
            counts[i] = 1 + counts.get(i, 0)
        
        for num, count in counts.items():
            groups[count].append(num)
        
        res = []

        for i in range(len(groups) - 1, 0, -1):
            for num in groups[i]:
                res.append(num)
                if len(res) == k:
                    return res
        
        return res
                

        
        


