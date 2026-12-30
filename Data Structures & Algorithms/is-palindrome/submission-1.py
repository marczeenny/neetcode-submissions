class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = ""
        for x in s:
            if x.isalpha() or x in {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}: s1+= x.lower()

        return s1[::-1] == s1