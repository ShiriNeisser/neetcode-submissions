class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int maxprofit =0;
        int buy = prices[0];
        for( int& sell: prices){
            maxprofit= max(maxprofit,sell-buy);
            buy = min (buy,sell);
        }
        return maxprofit;    
    }
};
