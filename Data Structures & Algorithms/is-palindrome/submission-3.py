class Solution:
    def isPalindrome(self, s: str) -> bool:
     #str -> bool
        x = ""

        for c in s:
            if c.isalnum():
                x += c.lower()
        return x == x[::-1] 
      