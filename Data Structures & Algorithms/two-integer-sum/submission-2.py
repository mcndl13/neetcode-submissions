class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        sum_map = {}

        for i in range(len(nums)):
            if (target - nums[i]) in sum_map:
                return [sum_map[target - nums[i]], i]
            sum_map[nums[i]] = i
        return []