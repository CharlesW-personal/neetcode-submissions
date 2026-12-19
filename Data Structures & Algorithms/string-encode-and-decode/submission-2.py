class Solution:

    def encode(self, strs: List[str]) -> str:

        strung = ""

        for i in strs:
            encoded = f'{len(i)}#{i}'
            strung+= encoded

        print(strung)
        return strung

    def decode(self, s: str) -> List[str]:
        r = 0
        l = 0
        result = []

        while r < len(s)-1:
            while s[r] != "#":
                r += 1
                if r >= len(s):
                    break
            
            slen = int(s[l:r])

            result.append(s[r+1:r+1+slen])

            l = r + 1 + slen
            r = r + 1 + slen
            

        return result






