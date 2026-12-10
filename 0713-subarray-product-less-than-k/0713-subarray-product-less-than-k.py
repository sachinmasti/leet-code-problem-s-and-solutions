class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        total = 0
        left,right = 0,0
        product =1

        if k<= 1:
            return 0

        while right < len(nums):
            product *= nums[right]

            while product >= k:
                product //= nums[left]
                left +=1
            total += (right - left + 1)
            right +=1
        return total