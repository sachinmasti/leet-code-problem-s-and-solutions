class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        max_len = 0

        left, right = 0, 0

        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])
                max_len = max(max_len, right - left + 1)
                right += 1

            else:
                seen.discard(s[left])
                left += 1
        return max_len
