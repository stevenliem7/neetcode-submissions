class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Possible conditions:
        1. mid greater than left
        - array is sorted already, only if nums[l] < nums[r]
        - array has mix up, happens if nums[l] < mid and mid > right, search RHS

        2. mid less than left
        - always search the right side
        - 
        """
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = l + (r - l) // 2
            print(l, mid, r)

            # array is already sorted
            if nums[mid] >= nums[l]:
                if nums[l] <= nums[mid] <= nums[r]:
                    r = mid - 1
                else:
                    l = mid + 1
            
            else:
                if nums[l] >= nums[mid] and nums[mid] >= nums[r]:
                    l = mid + 1
                else:
                    r = mid
            
        return nums[l]

