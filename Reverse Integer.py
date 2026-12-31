class Solution:
    def reverse(self, x: int) -> int:
        ans = 0

        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        sign = -1 if x < 0 else 1
        x = abs(x)

        while x != 0:
            digit = x % 10

            ans = (ans * 10) + digit
            x = x // 10

        ans = ans * sign

        if ans > INT_MAX or ans < INT_MIN:
            return 0

        return ans
