class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left,right = 0,num

        while left <= right:
            mid = (left + right) // 2
            square = mid * mid

            if square == num:
                return True
            elif square > num:
                right = (mid + num // mid) // 2
            else:
                left = mid + 1
        return False