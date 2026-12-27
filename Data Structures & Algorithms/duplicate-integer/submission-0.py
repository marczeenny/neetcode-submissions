class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        D = {}
        for i in range(len(nums)):
            if nums[i] in D: return True
            D[nums[i]] = True
        return False