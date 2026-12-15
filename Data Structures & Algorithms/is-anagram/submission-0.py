class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen={}
        seen2={}
        for x in list(s):
            if x in seen:
                seen[x] += 1
            else:
                seen[x] = 1
        for x in list(t):
            if x in seen2:
                seen2[x] += 1
            else:
                seen2[x] = 1
               
        return seen == seen2