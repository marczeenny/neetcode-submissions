class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        D = {}
        for i in range(n):
            D[nums[i]] = i
        
        for i in range(n):
            diff = target - nums[i]
            if diff in D and D[diff] != i: return [min(D[diff], i), max(D[diff], i)]

