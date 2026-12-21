class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = [1] * len(nums)
        cm = 1

        for i in range(1, len(nums), 1):
            cm = cm * nums[i-1]
            result[i] = cm

        
        cm = 1
        
        for i in range(len(result)-2, -1, -1):
            cm = cm * nums[i+1]
            result[i] *= cm

            

        return result



            
        
