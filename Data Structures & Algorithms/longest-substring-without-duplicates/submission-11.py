class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = right = 0
        seen = set()
        longest = temp_longest = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
                temp_longest -= 1
            seen.add(s[right])
            temp_longest += 1

            longest = max(temp_longest, longest)

        return longest