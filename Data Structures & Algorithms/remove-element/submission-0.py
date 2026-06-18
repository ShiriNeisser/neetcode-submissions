class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0
        for i,vali in enumerate(nums):
            if vali!= val:
                nums[k]= vali        
                k+=1
        return k
            



        