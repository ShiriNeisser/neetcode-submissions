class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map <int,int> pool;
        for (int i = 0; i < nums.size(); ++i) {
            int look_for = target-nums[i];
            if  (pool.find(look_for) != pool.end()){return {pool[look_for],i};}
            pool[nums[i]]=i;
        }
        return {0,1}; 
    } 
};