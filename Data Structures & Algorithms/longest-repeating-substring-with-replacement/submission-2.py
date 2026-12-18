class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ans = 0
        max_freq = 0
        left, right = 0, 0
        d = {}
        while left<=right and right<len(s):
            d[s[right]] = d.get(s[right], 0)+1
            max_freq = max(d[s[right]], max_freq)

            if (right-left+1) - max_freq > k:
                d[s[left]]-=1
                left += 1
                
            if (right-left+1) - max_freq <= k:
                ans = max(ans, right-left+1)
            right += 1
        return ans