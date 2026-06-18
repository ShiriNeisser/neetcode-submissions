class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candadate= nums[0]
        score =0
        for n in range(len(nums)):
            if candadate == nums[n]:
                score+=1
            if candadate !=nums[n]:
                score-=1
                if (score==0):
                    candadate = nums[n]
                    score+=1
        return candadate
                    

            


            
         


            
            
            
            
                
        