class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        smap = {}
        tmap = {}

         # first add all to separate dictionaries
        for i in range(len(s)):
            if s[i] not in smap:
                smap[s[i]] = 1
            else:
                smap[s[i]] += 1
        
        for i in range(len(t)):
            if t[i] not in tmap:
                tmap[t[i]] = 1
            else:
                tmap[t[i]] += 1
        
        # second, compare the dictionary entries
        return smap == tmap




