class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r=0,0
        n=len(s)
        max_l=0
        seen=set()
        while r<n:
            if s[r] not in seen:
                seen.add(s[r])
                max_l=max(max_l,r-l+1)
                r+=1
            else:
                seen.remove(s[l])
                l+=1
                
        return max_l
            

