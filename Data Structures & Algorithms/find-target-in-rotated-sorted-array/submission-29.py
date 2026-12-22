class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1

        l, r = 0, len(nums) - 1
        while l <= r:
            mid = l + (r - l) // 2
            print(l, mid, r)

            if nums[mid] == target:
                return mid

            # means left half is already sorted
            elif nums[mid] >= nums[l]:
                if nums[l] <= target <= nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1

            else:
                # if left is greater than target and right is less than target, our target is in RHS
                if nums[r] >= target >= nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
