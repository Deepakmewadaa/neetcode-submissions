class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        arr = [0]*26

        for i in range(len(s)):
            arr[ord(s[i])-97]+=1
        for j in range(len(t)):
            arr[ord(t[j])-97]-=1
        
        for k in range(len(arr)):
            if arr[k] != 0:
                return False
        return True
