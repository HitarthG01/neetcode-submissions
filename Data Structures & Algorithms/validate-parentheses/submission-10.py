class Solution:
    def isValid(self, s: str) -> bool:

        par_dict = {"}": "{", "]": "[", ")": "("}
        stack = []

        for char in s:
            if char in "({[":
                stack.append(char)
            elif char in ")}]":
                if stack == []:
                    return False
                elif par_dict[char] != stack[-1]:
                    return False
                else:
                    stack.pop()

        return stack == []
