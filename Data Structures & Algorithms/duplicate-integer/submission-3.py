class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range (len(nums)):
            for f in range (i+1, len(nums)):
                if nums[i]==nums[f]:
                    return True
        return False