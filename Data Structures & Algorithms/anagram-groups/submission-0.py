class Solution:        
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        divs = {}
        for i in range(len(strs)):
            se = "".join(sorted(list(strs[i])))
            if se in divs: divs[se].append(strs[i])
            else: divs[se] = [strs[i]]
        
        return list(divs.values())     
    
    




