class Solution {
public:
    bool isPalindrome(string s) {
        transform(s.begin(), s.end(), s.begin(), ::tolower);
        s.erase(remove_if(s.begin(),
        s.end(),
        [](unsigned char c) {return !isalnum(c);}),
        s.end());
        int left = 0;
        int right = s.length() - 1;
        while(left<right){
            if (s[left] != s[right]){return false;}
            else{
                left++; 
                right--;
                }
        }
        return true;               
    }
};
