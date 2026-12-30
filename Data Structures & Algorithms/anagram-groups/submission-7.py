class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        globall = {}
        # {key: [values] }

        for s in strs:
            # store counts of string as a key
            key = {}
            for ch in s:
                if ch not in key:
                    key[ch] = 1
                else: key[ch] += 1
            key = tuple(sorted(key.items()))

            if key not in globall:
                globall[key] = [s]
            else:
                globall[key].append(s)

        return list(globall.values())