class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        num_occu={}
        N = len(nums)
        for n in nums:
            num_occu[n]=num_occu.get(n,0)+1
            if num_occu[n] > N / 2: 
                return n
            
         


            
            
            
            
                
        