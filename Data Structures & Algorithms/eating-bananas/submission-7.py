import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        mid = 0

        while low <= high:
            mid = low + (high - low) // 2
            print(mid)

            hours = 0
            for num in piles:
                hours += math.ceil(num / mid)
            print(hours)
            
            # midpoint is too fast to eat, i.e. over h, go to lower
            # at rate of 12, hours=6, need to increase rate
            if hours <= h:
                high = mid - 1
            else:
                low = mid + 1
            
        return max(low, mid, high)


