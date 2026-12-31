class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        D = {}
        for i in range(n):
            x = target - numbers[i]
            if x in D: return [1+D[x], 1+i]
            D[numbers[i]] = i