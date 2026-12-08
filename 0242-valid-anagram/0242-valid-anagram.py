class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        if len(s) != len(t):
            return False
        for ss in s:
            hashmap[ss] = hashmap.get(ss, 0) + 1
        
        for tt in t:
            if tt not in hashmap:
                return False
            
            hashmap[tt] = hashmap[tt] - 1

            if hashmap[tt] < 0:
                return False
        return True
            

            
