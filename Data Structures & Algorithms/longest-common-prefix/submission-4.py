class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""

        if not strs:
            return result
        for i in range (len(strs[0])):
            for ch in strs:
                if len(ch)<=i or ch[i] != strs[0][i]: return result
            result+=strs[0][i]
        return result


        