class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        
        if len(set(nums)) == len(nums):
            return False
        
        hashmap = {}

        for i,j in enumerate(nums):
            if j in hashmap and i -  hashmap[j] <= k:
                return True
            else:
                hashmap[j] = i
        return False