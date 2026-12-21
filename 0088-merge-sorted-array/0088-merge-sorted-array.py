class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        writer = m + n -1

        i = m -1
        j = n -1

        while j >=0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[writer] = nums1[i]
                i -=1
            else:
                nums1[writer] = nums2[j]
                j -=1
            writer -=1