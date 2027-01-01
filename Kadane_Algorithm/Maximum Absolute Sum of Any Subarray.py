class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:

        current_sum1 = nums[0]
        current_sum2 = nums[0]
        max_sum = nums[0]
        min_sum = nums[0]

        for i in range(1, len(nums)):

            current_sum1 = max(current_sum1 + nums[i], nums[i])
            current_sum2 =min(current_sum2 + nums[i], nums[i])
            max_sum = max(max_sum, current_sum1)
            min_sum = min(min_sum, current_sum2)

        return max(max_sum, abs(min_sum))