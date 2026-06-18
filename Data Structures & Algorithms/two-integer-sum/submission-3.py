class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        occus={}
        for i in range (len(nums)):
            num= nums[i]
            lookfor= target-num
            if lookfor in occus: return [occus[lookfor],i]
            occus[num]= i
        
            



        