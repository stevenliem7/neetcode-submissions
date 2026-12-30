class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mapp = {}

        for i in range(len(nums)):
            if nums[i] not in mapp:
                # key = remainder
                mapp[target - nums[i]] = i
            else:
                return [mapp[nums[i]], i]
        