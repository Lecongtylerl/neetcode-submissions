class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums -> list[int]
        # output -> bool

        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False 
