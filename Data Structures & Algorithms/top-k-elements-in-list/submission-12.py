class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        # fill in frequency dictionary
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        
        # perform bucket sort
        bucket = [[] for _ in range(len(nums) + 1)]
        for num, count in freq.items():
            bucket[count].append(num)
            
        result = []
        for i in range(len(bucket) - 1, 0, -1):
            if bucket[i]:
                for n in bucket[i]:
                    result.append(n)
                if len(result) == k:
                    return result
        