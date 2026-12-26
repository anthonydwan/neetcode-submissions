class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            output += str(len(s))
            output += "#"
            output += s
        return output

    def decode(self, s: str) -> List[str]:
        c = ""
        i = 0
        output = [] 
        while i < len(s):
            if s[i] != "#":
                c += s[i]
                i +=1
            else:
                i = i+1
                output.append(s[i:i+int(c)])
                i = i+int(c)
                c = ""
        return output