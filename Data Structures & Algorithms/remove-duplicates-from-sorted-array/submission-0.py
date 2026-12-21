class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 0
        k = 0

        while l < len(nums):
            r = l + 1
            nums[k] = nums[l]
            while r < len(nums) and nums[l] == nums[r]:
                r += 1
            l = r
            k += 1
        return k