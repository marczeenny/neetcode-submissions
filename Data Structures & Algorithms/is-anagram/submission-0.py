class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n1, n2 = len(s), len(t)
        if n1 != n2: return False

        D1 = {}
        D2 = {}

        for i in range(n1):
            if s[i] in D1: D1[s[i]] += 1
            else: D1[s[i]] = 1

            if t[i] in D2: D2[t[i]] += 1
            else: D2[t[i]] = 1

        return D1 == D2