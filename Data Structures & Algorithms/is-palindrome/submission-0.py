class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        rpoint = len(s) - 1
        lpoint = 0

        while lpoint < rpoint:
            while lpoint < rpoint and not s[lpoint].isalnum():
                lpoint += 1

            while lpoint < rpoint and not s[rpoint].isalnum():
                rpoint -= 1

            print(s[lpoint])
            print(s[rpoint])

            if s[lpoint].lower() != s[rpoint].lower():
                return False

            lpoint += 1
            rpoint -= 1

        return True



        
