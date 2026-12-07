class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        counts1=[0]*26
        for c in s1:
            counts1[ord(c)-ord('a')]+=1
        left=0
        n1=len(s1)
        n2=len(s2)
        counts2=[0]*26
        for right in range(n2):
            if right-left+1>n1:
                counts2[ord(s2[left])-ord('a')]-=1
                left+=1
            counts2[ord(s2[right])-ord('a')]+=1
            if right-left+1==n1:
                if counts1==counts2:
                    return True
                
        return False


