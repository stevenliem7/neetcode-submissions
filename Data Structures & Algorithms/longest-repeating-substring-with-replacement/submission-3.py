class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = longest = 0
        seen = {}

        for r in range(len(s)): 
            
            # first add to dict
            if s[r] in seen:
                seen[s[r]] += 1
            else:
                seen[s[r]] = 1
            
            # can't replace -> no. of replacements = window size - max count
            while (r - l + 1) - max(seen.values()) > k:
                seen[s[l]] -= 1
                l += 1

            # longest = max count + no of possible replacements
            longest = max(longest,  (r - l + 1))
        
        return longest
