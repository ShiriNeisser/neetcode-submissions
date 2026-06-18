class Solution {
public:
    int hammingWeight(uint32_t n) {
        uint32_t div =n;
        uint32_t mod = 0;
        int cnt =0;
        if (n ==1) return 1;
        if (n==0) return 0;
        while(div>0){
            mod = div%2;
            if (mod==1){
                cnt+=1;
            }
            div >>= 1;    
        }
        return cnt;

    }
};
