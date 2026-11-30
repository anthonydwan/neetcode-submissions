class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        l = min(len(s) for s in strs)
        output = ""
        for i in range(l):
            for j in range(1, len(strs)):
                if strs[j][i] != strs[j-1][i]:
                    return output
            output += strs[0][i]
        
        return output
                