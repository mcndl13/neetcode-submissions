class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        snums = sorted(nums)

        return snums[len(nums)//2]
        