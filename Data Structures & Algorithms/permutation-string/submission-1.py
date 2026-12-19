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

        h1 = {}
        for ch in s1:
            h1[ch] = h1.get(ch, 0) + 1
        
        for i in range(len(s2)-len(s1)+1):
            h2 = {}
            for j in range(i, i+len(s1)):
                c = s2[j]
                h2[c] = h2.get(c, 0) + 1
            if h1==h2:
                return True
        return False