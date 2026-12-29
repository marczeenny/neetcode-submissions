class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        D = {}
        L = [0] * k
        n = len(nums)
        for i in range(n):
            if nums[i] in D: D[nums[i]] += 1
            else: D[nums[i]] = 1

        buckets = [[] for _ in range(n)]
        for key,value in D.items():
            buckets[value-1].append(key)

        a = n-1
        c = 0
        result = []
        while c < k:
            if len(buckets[a]) > k - c:
                buckets[a].sort()
                for i in range(0, k-c, -1):
                    result.append(buckets[a][i])
                return result
            else:
                c += len(buckets[a])
                if buckets[a]: result.extend(buckets[a]) 
                a -= 1
        return result
