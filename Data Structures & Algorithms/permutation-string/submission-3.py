class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # BRUTE FORCE

        # for i in range(len(s2)):
        #     curr = ""
        #     for j in range(i, len(s2)):
        #         curr += s2[j]
        #         if sorted(curr) == sorted(s1):
        #             return True
        # return False

        # 2nd approach

        # h1 = {}
        # for ch in s1:
        #     h1[ch] = h1.get(ch, 0) + 1
        
        # for i in range(len(s2)-len(s1)+1):
        #     h2 = {}
        #     for j in range(i, i+len(s1)):
        #         c = s2[j]
        #         h2[c] = h2.get(c, 0) + 1
        #     if h1==h2:
        #         return True
        # return False

        # SLIDING WINDOW SOLUTION

        if len(s1)>len(s2):
            return False
        freq1 = [0]*26
        for ch in s1:
            freq1[ord(ch)-97] += 1
        
        l, r = 0, len(s1)-1
        freq2 = [0]*26
        for i in range(r+1):
            freq2[ord(s2[i])-97] += 1

    
        while l<=r and r<len(s2):
            if freq1==freq2:
                return True
            freq2[ord(s2[l])-97] -= 1 
            r+=1 
            l+=1
            if r<len(s2):
                freq2[ord(s2[r])-97] += 1
        return False
            





