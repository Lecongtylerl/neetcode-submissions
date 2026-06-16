class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x = list(s)
        y = list(t)
        z = []

        if len(x)!= len(y):
            return False
        
        return sorted(x) == sorted(y)

        