class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:


        #binary search on array of values representing k
        # starting value could be piles.sort()[-1] i.e. the largest
        # for varying k, ha (hours actual) will vary. ha < h
        # calculate ha on the fly?
        # ha is sum of piles[i] divided by k rounded up where there's leftover

        r = max(piles)
        l = 1

        while l <= r:
            k = (l+r)//2
            hours = sum((pile + k - 1)// k for pile in piles)
            print(l, r, k, hours)
            if hours > h:
                l = k + 1
            elif hours <= h:
                ans = k
                r = k - 1
        return ans


