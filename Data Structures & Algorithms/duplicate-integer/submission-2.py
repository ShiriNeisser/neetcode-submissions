class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        diction = set()
        for num in nums:
            if num in diction: return True
            diction.add(num)
        return False
        