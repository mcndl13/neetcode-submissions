class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        h_map = {')':'(', '}':'{', ']':'['}

        for char in s:
            if char in h_map:
                if len(stack) == 0 or stack[-1] != h_map[char]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(char)

        return len(stack) == 0