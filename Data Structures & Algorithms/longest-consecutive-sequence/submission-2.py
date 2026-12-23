class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        #Sorting will be at least n logn

        #transfor into sets iterate over O(n) set look up is O(1)

        s = set(nums)
        res = 0

        for num in s:
            if (num - 1) not in s:
                seq = 1
                next_num = num + 1
                while next_num in s:
                    next_num += 1
                    seq += 1
                if seq > res:
                    res = seq
        return res