class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        table = {}
        for i in range(len(s)):
            if s[i] in table:
                table[s[i]]+=1
            else:
                table[s[i]]=1
        for j in range(len(t)):
            if t[j] not in table:
                return False
            else:
                if table[t[j]] <= 0:
                    return False
                else:
                    table[t[j]]-=1
        
        for k in table:
            if table[k] != 0:
                return False
        return True