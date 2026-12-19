class Solution:
    def mySqrt(self, x: int) -> int:

        l, r = 0, x

        if x == 0 or x == 1:
            return x


        while l <= r:

            mid = (l + r) // 2

            if x // mid > mid:
                l = mid + 1

            elif x // mid < mid:
                r = mid - 1

            else:
                return mid

        return r         