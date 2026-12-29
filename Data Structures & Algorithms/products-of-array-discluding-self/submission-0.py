class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        total = 1
        zero_index = -1
        result = [0] * n
        for i in range(n):
            if nums[i] == 0:
                if zero_index == -1: 
                    zero_index = i
                    continue
                else: return result
            total *= nums[i]
        
        if zero_index != -1: 
            result[zero_index] = total
            return result
        
        for i in range(n):
            result[i] = total // nums[i]

        return result