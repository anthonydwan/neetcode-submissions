class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # k is the allowance of random characters other than most freq
        counter = [0]*26
        l = 0
        output = 0
        for r in range(len(s)):
            counter[ord(s[r])-ord("A")] +=1
            # window - most freq = random
            while (r-l+1) - max(counter) > k:
                counter [ord(s[l])-ord("A")] -=1
                l +=1
            output = max(output, r-l+1)
        return output