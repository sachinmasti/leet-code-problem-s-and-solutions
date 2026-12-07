class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left, right = 0, 0
        min_len = len(nums) + 1
        window_sum = 0

        while right < len(nums):
            window_sum += nums[right]

            while window_sum >= target:
                min_len = min(min_len, right - left + 1)
                window_sum -= nums[left]
                left += 1

            right += 1

        if min_len >= len(nums) + 1:
            return 0

        return min_len
