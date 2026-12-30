class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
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
        maxx = smap if len(smap) > len(tmap) else tmap
        minn = smap if len(smap) <= len(tmap) else tmap
        for k, v in maxx.items():
            if not minn.get(k):
                return False
            if minn[k] != v:
                return False

        return True




