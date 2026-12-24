class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        for i in range(200):
            if i >= len(strs[0]):
                return res
            temp = res + strs[0][i]
            for word in strs:
                if (i >= len(word)) or word[i] != temp[i]:
                    return res
            
            res = temp