class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        max_len = 0
        # curr = ""
        d = {}
        while left<=right and right < len(s):
            # curr += s[right]
            d[s[right]] = d.get(s[right], 0) + 1
            
            while d[s[right]]>1:
                d[s[left]]-=1
                left+=1
            right+=1
            max_len = max(max_len, right-left)
        # print(curr)
        return max_len