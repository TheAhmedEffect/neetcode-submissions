class Solution:
    def isPalindrome(self, s: str) -> bool:
        c = []
        for ch in s:
            if ch.isalnum():
                c.append(ch.lower())
        s="".join(c)
        l=0
        r=len(s)-1
        while l<r:
            if s[l]!=s[r]:
                return  False
            l+=1
            r-=1
        return True
