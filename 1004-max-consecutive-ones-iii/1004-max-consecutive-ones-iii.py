class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left, right = 0, 0
        max_len = 0
        zeros = 0

        while right < len(nums):

            if nums[right] == 0:
                zeros += 1

            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1

            max_len = max(max_len, right - left + 1)
            right += 1

        return max_len
