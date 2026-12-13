class Solution:
    def isPalindrome(self, s: str) -> bool:

        s_new = s.lower()
        s_new = "".join(char for char in s_new if char.isalnum())

        left = 0
        right = len(s_new) - 1

        while left <= right:
            if s_new[left] != s_new[right]:
                return False
            left = left + 1
            right = right - 1
        return True
