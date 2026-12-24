class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l, r = 0, len(heights)-1
        maxvol = 0

        while l < r:
            lh = heights[l]
            rh = heights[r]            
            w = r-l
            h = min(lh,rh)
            vol = w*h
            maxvol = max(maxvol,vol)

            

            if lh < rh:
                l += 1
            elif lh > rh:
                r -= 1
            else:
                l += 1
        
        return maxvol

