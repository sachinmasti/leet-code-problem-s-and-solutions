class Solution:

    @staticmethod
    def func(nums: list[int], target: int) -> list[int]:
        left, right = 0, len(nums) - 1
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            elif nums[mid] == target:
                ans = mid

                right = mid - 1
        return ans

    @staticmethod
    def func1( nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            elif nums[mid] == target:
                ans = mid
                left = mid + 1

        return ans

    def searchRange(self, nums: list[int], target: int) -> list[int]:
        return [self.func(nums, target), self.func1(nums, target)]