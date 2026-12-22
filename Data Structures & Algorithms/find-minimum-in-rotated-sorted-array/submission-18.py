class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        # start with pointers at each end and one in the middle
        # if l < m < r then n rotations
        # if l < m > r its in the right half
        # if l > m < r its left
        # if l > m < r its found

        l = 0
        r = len(nums)-1

        while l <= r:
            m = (l+r)//2

            if nums[m] < nums[m-1]:
                return nums[m]

            elif m<len(nums)-1 and nums[m] > nums[m+1]:
                return nums[m+1]

            elif nums[l] > nums[m]:
                #look left
                r = m - 1

            elif nums[m] > nums[r]:
                l = m + 1
            
            else:
                return nums[0]







