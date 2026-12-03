class Solution:
    def helper(self, s):
            stack = []

            for ch in s:
                if ch == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(ch)

            return stack

    def backspaceCompare(self, s: str, t: str) -> bool:
        return self.helper(s) == self.helper(t)
        